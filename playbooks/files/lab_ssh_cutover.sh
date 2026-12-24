#!/bin/sh
set -eu
[ "$(id -u)" = 0 ] && [ "$(hostname)" = ubuntu-test-1 ] || exit 1
umask 077
base=/root/firewall-before-ansible.VqPFEa
boot=/etc/iptables/rules.v4
socket=/etc/systemd/system/ssh.socket.d/zz-nima-lab-dual-port.conf

case "${1:-}" in
  prepare)
    candidate="$base/candidate-8090-only.v4"
    test -s "$candidate"
    /usr/sbin/iptables-restore --test < "$candidate"
    grep -Fxq 'ListenStream=192.168.250.51:22' "$socket"
    grep -Fxq 'ListenStream=192.168.250.51:8090' "$socket"
    systemctl is-active --quiet fail2ban.service
    tx=$(mktemp -d "$base/cutover.XXXXXX")
    cp -- "$boot" "$tx/boot.v4"
    cp -- "$socket" "$tx/socket.conf"
    cp -- "$candidate" "$tx/final.v4"
    printf '%s\n' '[Socket]' 'ListenStream=' \
      'ListenStream=192.168.250.51:8090' > "$tx/final-socket.conf"
    printf '%s\n' "$tx"
    ;;
  apply|rollback)
    tx=${2:?missing transaction path}
    case "$tx" in "$base"/cutover.??????) ;; *) exit 2 ;; esac
    test -d "$tx"
    if [ "$1" = apply ]; then
      cmp -s "$boot" "$tx/boot.v4"
      cmp -s "$socket" "$tx/socket.conf"
      /usr/sbin/iptables-restore --test < "$tx/final.v4"
      systemctl stop fail2ban.service
      install -m 0600 "$tx/final.v4" "$boot"
      /usr/sbin/iptables-restore < "$boot"
      systemctl start fail2ban.service
      install -m 0644 "$tx/final-socket.conf" "$socket"
      /usr/sbin/sshd -t
      systemctl daemon-reload
      systemd-analyze verify ssh.socket
      systemctl stop ssh.socket ssh.service
      systemctl start ssh.socket
      touch "$tx/applied"
    else
      rc=0
      install -m 0600 "$tx/boot.v4" "$boot" || rc=1
      install -m 0644 "$tx/socket.conf" "$socket" || rc=1
      systemctl stop fail2ban.service || rc=1
      /usr/sbin/iptables-restore < "$tx/boot.v4" || rc=1
      systemctl start fail2ban.service || rc=1
      systemctl daemon-reload || rc=1
      systemctl stop ssh.socket ssh.service || rc=1
      systemctl start ssh.socket || rc=1
      [ "$rc" -ne 0 ] || touch "$tx/rolled-back"
      exit "$rc"
    fi
    ;;
  *) exit 2 ;;
esac
