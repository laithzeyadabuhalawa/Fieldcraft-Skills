# Portability

Fieldcraft skills are plain folders with a SKILL.md entry point, YAML frontmatter, and Markdown instructions. They do not depend on a particular AI product or hidden runtime.

Tool implementations can differ. Before installation, check the target tool’s current documentation for:

- The expected skills directory and discovery rules.
- Supported frontmatter fields and metadata limits.
- Whether linked references and scripts are available at runtime.
- Any requirements for tool permissions, invocation, or packaging.

The repository’s required fields are name, description, and metadata.category. The category is used by this repository’s catalog tooling; a target tool may ignore it.

Skills describe workflows but do not grant access to tools, credentials, or external systems. A person or tool applying a skill remains responsible for authorization and safe handling of data.
