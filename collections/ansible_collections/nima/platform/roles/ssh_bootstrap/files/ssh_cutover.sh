#!/bin/sh
set -eu
PATH=/usr/sbin:/usr/bin:/sbin:/bin
export PATH
umask 077
[ "$(id -u)" = 0 ] || exit 1

base=/var/lib/nima-ssh-bootstrap
daemon=/etc/ssh/sshd_config
socket=/etc/systemd/system/ssh.socket.d/override.conf
boot=/etc/iptables/rules.v4
boot_unit=nima-lab-iptables-restore.service
unit_path=/etc/systemd/system/$boot_unit

die() { printf '%s\n' "$*" >&2; exit 1; }
saved() {
  [ ! -e "$1" ] && [ ! -L "$1" ] || cp -a -- "$1" "$2"
}
restore() {
  if [ -e "$2" ] || [ -L "$2" ]; then
    rm -f -- "$1" && cp -a -- "$2" "$1"
  else
    rm -f -- "$1"
  fi
}
load_rules() {
  if systemctl is-active --quiet fail2ban.service; then
    systemctl stop fail2ban.service || return 1
    rc=0
    iptables-restore -w 10 < "$1" || rc=1
    systemctl start fail2ban.service || rc=1
    return "$rc"
  fi
  iptables-restore -w 10 < "$1"
}
restart_socket() {
  sshd -t &&
    systemctl daemon-reload &&
    systemd-analyze verify ssh.socket &&
    systemctl stop ssh.socket ssh.service &&
    systemctl start ssh.socket
}

install -d -m 0700 "$base"
exec 9>"$base/lock"
flock -w 50 9 || die 'Another migration worker is still running'

mode=${1:-}
if [ "$mode" = prepare ]; then
  listen_address=${2:?IPv4 listen address required}
  printf '%s\n' "$listen_address" | grep -Eq '^([0-9]{1,3}\.){3}[0-9]{1,3}$' ||
    die 'Invalid listen address'

  for old in "$base"/tx.??????; do
    [ ! -e "$old/pending" ] || die 'Another transaction is pending'
  done
  systemctl is-active --quiet ssh.socket || die 'An active ssh.socket is required'
  systemctl is-enabled --quiet ssh.socket || die 'ssh.socket must already be enabled for boot'
  if command -v ufw >/dev/null 2>&1; then
    [ "$(LC_ALL=C ufw status)" = 'Status: inactive' ] || die 'Active UFW is not supported'
  fi
  for other in nftables.service netfilter-persistent.service firewalld.service; do
    if systemctl is-active --quiet "$other" || systemctl is-enabled --quiet "$other"; then
      die "A competing firewall service was found: $other"
    fi
  done
  for dropin in /etc/systemd/system/ssh.socket.d/*.conf; do
    if [ -e "$dropin" ] && [ "$dropin" != "$socket" ]; then
      die "Unexpected SSH socket override: $dropin"
    fi
  done
  tx=$(mktemp -d "$base/tx.XXXXXX")
  saved "$daemon" "$tx/old.sshd"
  saved "$socket" "$tx/old.socket"
  saved "$boot" "$tx/old.boot"
  # Preserve credentials and access policy; replace only global listen directives.
  awk '
    BEGIN { global = 1 }
    tolower($1) == "match" { global = 0 }
    global && (tolower($1) == "port" || tolower($1) == "listenaddress") { next }
    { print }
  ' "$tx/old.sshd" > "$tx/auth-and-policy"
  {
    printf '%s\n' 'Port 22' 'Port 8090' "ListenAddress $listen_address"
    cat "$tx/auth-and-policy"
  } > "$tx/dual.sshd"
  {
    printf '%s\n' 'Port 8090' "ListenAddress $listen_address"
    cat "$tx/auth-and-policy"
  } > "$tx/final.sshd"
  printf '%s\n' "$listen_address" > "$tx/address"
  # On a fresh nft backend a table may not have been created yet.
  # Record its equivalent empty ACCEPT policy so rollback also removes new rules.
  for table in filter mangle; do
    iptables -t "$table" -S >/dev/null
    iptables-save -t "$table" > "$tx/live.$table"
    if [ ! -s "$tx/live.$table" ]; then
      case "$table" in
        filter) chains='INPUT FORWARD OUTPUT' ;;
        mangle) chains='PREROUTING INPUT FORWARD OUTPUT POSTROUTING' ;;
      esac
      {
        printf '*%s\n' "$table"
        for chain in $chains; do printf ':%s ACCEPT [0:0]\n' "$chain"; done
        printf '%s\n' COMMIT
      } > "$tx/live.$table"
    fi
    grep -Fxq "*$table" "$tx/live.$table" || die "Cannot save $table for rollback"
  done
  cat "$tx/live.filter" "$tx/live.mangle" > "$tx/live.v4"
  iptables-restore --test < "$tx/live.v4"
  printf '%s\n' "$tx"
  exit 0
fi

tx=${2:?transaction directory required}
case "$tx" in "$base"/tx.??????) ;; *) die 'Invalid transaction path';; esac
[ -d "$tx" ] && [ ! -L "$tx" ] || die 'Missing transaction'
check_running() {
  [ -e "$tx/pending" ] && [ ! -e "$tx/committed" ] && [ ! -e "$tx/rolled-back" ] ||
    die 'Transaction is no longer active'
}
case "$mode" in
  validate)
    iptables-restore --test < "$tx/dual.v4"
    iptables-restore --test < "$tx/final.v4"
    address=$(cat "$tx/address")
    for config in dual final; do
      sshd -T -f "$tx/$config.sshd" > "$tx/$config.effective"
      case "$config" in
        dual) ports='22 8090' ;;
        final) ports='8090' ;;
      esac
      for port in $ports; do
        printf 'port %s\nlistenaddress %s:%s\n' "$port" "$address" "$port"
      done | LC_ALL=C sort > "$tx/$config.expected"
      awk '$1 == "port" || $1 == "listenaddress"' "$tx/$config.effective" |
        LC_ALL=C sort > "$tx/$config.actual"
      cmp -s "$tx/$config.expected" "$tx/$config.actual" ||
        die "Conflicting SSH Include or listen settings in $config configuration"
    done
    ;;
  dual|final)
    if [ "$mode" = dual ]; then
      [ ! -e "$tx/dual.done" ] || die 'Dual worker already ran'
      for old in "$base"/tx.??????; do
        [ ! -e "$old/pending" ] || die 'Another transaction is pending'
      done
      cmp -s "$daemon" "$tx/old.sshd" || die 'SSH config changed after preparing'
      if [ -e "$socket" ]; then
        cmp -s "$socket" "$tx/old.socket" || die 'SSH socket changed after preparing'
      else
        [ ! -e "$tx/old.socket" ] || die 'SSH socket file was removed after preparing'
      fi
      touch "$tx/pending"
    else
      check_running
      test -f "$tx/dual.done"
    fi
    test -s "$tx/$mode.expected"
    iptables-restore --test < "$tx/$mode.v4"
    install -d -m 0755 /etc/systemd/system/ssh.socket.d
    install -m 0600 "$tx/$mode.sshd" "$daemon"
    install -m 0644 "$tx/$mode.socket" "$socket"
    load_rules "$tx/$mode.v4"
    restart_socket
    touch "$tx/$mode.done"
    ;;
  rollback)
    [ ! -e "$tx/committed" ] && [ -e "$tx/pending" ] || exit 0
    rc=0
    restore "$daemon" "$tx/old.sshd" || rc=1
    restore "$socket" "$tx/old.socket" || rc=1
    restore "$boot" "$tx/old.boot" || rc=1
    if [ -e "$tx/created-unit" ]; then
      systemctl disable "$boot_unit" || rc=1
      rm -f -- "$unit_path" || rc=1
    elif [ -e "$tx/enabled-unit" ]; then
      systemctl disable "$boot_unit" || rc=1
    fi
    load_rules "$tx/live.v4" || rc=1
    restart_socket || rc=1
    if [ "$rc" = 0 ]; then
      touch "$tx/rolled-back"
      rm -f -- "$tx/pending"
    fi
    exit "$rc"
    ;;
  commit)
    timer=${3:?timer required}
    case "$timer" in nima-ssh-tx-??????-rollback.timer) ;; *) die 'Invalid rollback timer';; esac
    check_running
    test -f "$tx/final.done"
    systemctl is-active --quiet "$timer"
    install -d -m 0755 /etc/iptables
    install -m 0600 "$tx/final.v4" "$boot"
    if [ ! -e "$unit_path" ]; then
      touch "$tx/created-unit"
      cat > "$unit_path" <<'UNIT'
[Unit]
Description=Restore validated Lab IPv4 firewall rules
Wants=network-pre.target
Before=network-pre.target fail2ban.service

[Service]
Type=oneshot
ExecStart=/usr/sbin/iptables-restore /etc/iptables/rules.v4
RemainAfterExit=yes

[Install]
WantedBy=multi-user.target
UNIT
      chmod 0644 "$unit_path"
    else
      grep -Fxq 'ExecStart=/usr/sbin/iptables-restore /etc/iptables/rules.v4' "$unit_path" ||
        die 'Existing firewall boot unit does not load the expected rules'
    fi
    systemd-analyze verify "$unit_path"
    systemctl daemon-reload
    if ! systemctl is-enabled --quiet "$boot_unit"; then
      touch "$tx/enabled-unit"
      systemctl enable "$boot_unit"
    fi
    systemctl is-active --quiet "$timer"
    touch "$tx/committed"
    rm -f -- "$tx/pending"
    systemctl stop "$timer"
    ;;
  *) die 'Unknown transaction action';;
esac
