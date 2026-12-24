# Galaxy collection lifecycle

The reusable content is a normal collection rooted at:

```text
collections/ansible_collections/nima/platform/
```

Install pinned third-party runtime dependencies:

```bash
make deps
```

The dependency manifest is `collections/requirements.yml` and currently contains `community.general` and `ansible.posix`.

Build the maintained collection:

```bash
make build-collection
```

The artifact is created under `artifacts/collections/`.

Before publishing a release, update the semantic version in `galaxy.yml`, run validation, build the artifact, and publish it to Ansible Galaxy or an internal Galaxy-compatible service. Publishing is a separate, explicitly approved operation.
