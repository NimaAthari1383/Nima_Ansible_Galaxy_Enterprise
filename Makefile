SHELL := /bin/bash
COLLECTION_DIR := collections/ansible_collections/nima/platform
VENV_DIR ?= .venv
VENV_PYTHON := $(VENV_DIR)/bin/python
INVENTORY ?= inventories/lab/hosts.yml
PLAYBOOK ?=
ARGS ?=

.PHONY: help venv dev-deps runtime-deps deps static inventory lint yaml-lint syntax validate \
        build-collection list-playbooks runner runner-once test-runner run bootstrap baseline defaults docker docker-servers \
        network nginx observability zsh clean

help:
	@printf '%s\n' \
	  'make dev-deps       Install local validation tools' \
	  'make runtime-deps   Install runtime Python dependencies' \
	  'make deps           Install Ansible Galaxy collections' \
	  'make validate       Run all local static and Ansible checks' \
	  'make list-playbooks List available top-level playbooks' \
	  'make run PLAYBOOK=playbooks/baseline.yml [INVENTORY=...] [ARGS=...]' \
	  'make build-collection Build nima.platform Galaxy artifact' \
	  'make runner         Watch files and run the interactive pipeline' \
	  'make runner-once    Run the interactive pipeline once'

venv:
	@if [ ! -x "$(VENV_PYTHON)" ]; then python3 -m venv "$(VENV_DIR)"; fi

dev-deps: venv
	$(VENV_PYTHON) -m pip install -r requirements-dev.txt

runtime-deps: venv
	$(VENV_PYTHON) -m pip install -r requirements-runtime.txt

deps:
	ansible-galaxy collection install -r collections/requirements.yml -p collections --force

static:
	python3 scripts/validate_structure.py

inventory:
	ansible-inventory -i $(INVENTORY) --graph

lint:
	ansible-lint playbooks $(COLLECTION_DIR)

yaml-lint:
	yamllint playbooks inventories collections/requirements.yml $(COLLECTION_DIR)

syntax:
	@set -e; for f in playbooks/*.yml; do \
	  echo "==> $$f"; \
	  ansible-playbook -i $(INVENTORY) --syntax-check "$$f"; \
	done

validate: static inventory yaml-lint lint syntax

build-collection:
	mkdir -p artifacts/collections
	ansible-galaxy collection build $(COLLECTION_DIR) --force --output-path artifacts/collections

runner:
	python3 runner/runner.py --watch

runner-once:
	python3 runner/runner.py --once

test-runner:
	python3 -m unittest discover -s runner/tests -v

list-playbooks:
	@find playbooks -maxdepth 1 -type f -name '*.yml' -printf '%p\n' | sort

run:
	@test -n "$(PLAYBOOK)" || (echo 'ERROR: set PLAYBOOK=playbooks/<name>.yml' >&2; exit 2)
	@test -f "$(PLAYBOOK)" || (echo "ERROR: playbook not found: $(PLAYBOOK)" >&2; exit 2)
	ansible-playbook -i $(INVENTORY) $(PLAYBOOK) $(ARGS)

bootstrap:
	ansible-playbook -i $(INVENTORY) playbooks/bootstrap.yml $(ARGS)

baseline:
	ansible-playbook -i $(INVENTORY) playbooks/baseline.yml $(ARGS)

defaults:
	ansible-playbook -i $(INVENTORY) playbooks/defaults.yml $(ARGS)

docker:
	ansible-playbook -i $(INVENTORY) playbooks/docker.yml $(ARGS)

docker-servers:
	ansible-playbook -i $(INVENTORY) playbooks/docker_servers.yml $(ARGS)

network:
	ansible-playbook -i $(INVENTORY) playbooks/network.yml $(ARGS)

nginx:
	ansible-playbook -i $(INVENTORY) playbooks/nginx.yml $(ARGS)

observability:
	ansible-playbook -i $(INVENTORY) playbooks/observability.yml $(ARGS)

zsh:
	ansible-playbook -i $(INVENTORY) playbooks/zsh.yml $(ARGS)

clean:
	rm -rf artifacts
