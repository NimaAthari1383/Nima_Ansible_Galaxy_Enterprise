IMAGE_ubuntu_2204   = "bento/jammy64-local"
IMAGE_Debian_12     = "bento/debian-12"

ENV['VAGRANT_NO_PARALLEL'] = 'yes'

Vagrant.configure(2) do |config|

  # Optional local account provisioning. No fixed password or implicit NOPASSWD sudo.
  # Set NIMA_VAGRANT_PASSWORD through a secure local environment mechanism only when needed.
  config.vm.provision "shell",
    env: {
      "NIMA_VAGRANT_PASSWORD" => ENV.fetch("NIMA_VAGRANT_PASSWORD", ""),
      "NIMA_VAGRANT_ALLOW_NOPASSWD_SUDO" => ENV.fetch("NIMA_VAGRANT_ALLOW_NOPASSWD_SUDO", "0")
    },
    inline: <<-SHELL
      set -eu
      if [ -n "$NIMA_VAGRANT_PASSWORD" ]; then
        if ! id nima >/dev/null 2>&1; then
          useradd -m -s /bin/bash nima
        fi
        printf '%s:%s\n' nima "$NIMA_VAGRANT_PASSWORD" | chpasswd
        usermod -aG sudo nima
        if [ -f /home/vagrant/.ssh/authorized_keys ]; then
          install -d -o nima -g nima -m 0700 /home/nima/.ssh
          install -o nima -g nima -m 0600 /home/vagrant/.ssh/authorized_keys /home/nima/.ssh/authorized_keys
        fi
        if [ "$NIMA_VAGRANT_ALLOW_NOPASSWD_SUDO" = "1" ]; then
          printf '%s\n' 'nima ALL=(ALL) NOPASSWD:ALL' > /etc/sudoers.d/nima
          chmod 0440 /etc/sudoers.d/nima
          visudo -cf /etc/sudoers.d/nima
        else
          rm -f /etc/sudoers.d/nima
        fi
      else
        echo "NIMA_VAGRANT_PASSWORD not set; optional nima account provisioning skipped."
      fi
    SHELL
  # config.disksize.size = '50GB'

  Nodes1 = 0
  (1..Nodes1).each do |gitlab|
    config.vm.define "gitlab-server-#{gitlab}" do |gitlab_vm|
      gitlab_vm.vm.box = IMAGE_Debian_12
      gitlab_vm.vm.hostname = "gitlab-server-#{gitlab}.domain.local"
      gitlab_vm.vm.network "private_network", ip: "192.168.56.1#{gitlab}"
      gitlab_vm.vm.network "forwarded_port", guest: 22, host: 2211, id: "ssh"
      gitlab_vm.vm.provider "virtualbox" do |v|
        v.name = "gitlab-server-#{gitlab}"
        v.memory = 8196
        v.cpus = 4
        # v.disksize.size = '50GB'
        # v.customize ["modifyhd", "#{Dir.pwd}/.vagrant/machines/default/virtualbox/disk.vmdk", "--resize", 50000]
      end
    end
  end

  Nodes2 = 0
  (1..Nodes2).each do |docker|
    config.vm.define "docker-server-#{docker}" do |docker_vm|
      docker_vm.vm.box = IMAGE_Debian_12
      docker_vm.vm.hostname = "docker-server-#{docker}.domain.local"
      docker_vm.vm.network "private_network", ip: "192.168.56.3#{docker}"
      docker_vm.vm.network "forwarded_port", guest: 22, host: 2231, id: "ssh"
      docker_vm.vm.provider "virtualbox" do |v|
        v.name = "docker-server-#{docker}"
        v.memory = 1024
        v.cpus = 1
      end
    end
  end


  Nodes3 = 0
  (1..Nodes3).each do |nginx|
    config.vm.define "nginx-server-#{nginx}" do |nginx_vm|
      nginx_vm.vm.box = IMAGE_Debian_12
      nginx_vm.vm.hostname = "nginx-server-#{nginx}.domain.local"
      nginx_vm.vm.network "private_network", ip: "192.168.56.5#{nginx}"
      nginx_vm.vm.network "forwarded_port", guest: 22, host: 2251, id: "ssh"
      nginx_vm.vm.provider "virtualbox" do |v|
        v.name = "nginx-server-#{nginx}"
        v.memory = 1024
        v.cpus = 1
      end
    end
  end


  Nodes4 = 0
  (1..Nodes4).each do |wordpress|
    config.vm.define "wordpress-server-#{wordpress}" do |wordpress_vm|
      wordpress_vm.vm.box = IMAGE_Debian_12
      wordpress_vm.vm.hostname = "wordpress-server-#{wordpress}.domain.local"
      wordpress_vm.vm.network "private_network", ip: "192.168.56.7#{wordpress}"
      wordpress_vm.vm.network "forwarded_port", guest: 22, host: 2271, id: "ssh"
      wordpress_vm.vm.provider "virtualbox" do |v|
        v.name = "wordpress-server-#{wordpress}"
        v.memory = 1024
        v.cpus = 1
      end
    end
  end


  # ===========================================
  # ASMA WP TEST - UBUNTU 22.04 LTS
  # ===========================================

  config.vm.define "asma-wp-test" do |asma_wp_test|
    # Operating System
    asma_wp_test.vm.box = IMAGE_ubuntu_2204
    # Hostname
    asma_wp_test.vm.hostname = "asma-wp-test.nima.local"
    # Host-only network
    asma_wp_test.vm.network "private_network",
      ip: "192.168.252.100",
      netmask: "255.255.255.0"
    # SSH port forwarding
    asma_wp_test.vm.network "forwarded_port",
      guest: 22,
      host: 8090,
      host_ip: "127.0.0.1",
      id: "ssh"
    # Primary disk: 80GB
    asma_wp_test.vm.disk :disk,
      size: "80GB",
      primary: true

    # VirtualBox configuration
    asma_wp_test.vm.provider "virtualbox" do |vb|
      vb.name = "Asma-WP-Test-2204"
      vb.memory = 8192
      vb.cpus = 4
      vb.gui = false
    end
    # Optional nima account provisioning is defined once above and requires an explicit local secret.
  end

  # config.vm.provision "ansible" do |ansible|
  #   ansible.playbook = "playbooks/defaults.yml"
  #   ansible.inventory_path = "inventories/lab/hosts.yml"
  # end

end
