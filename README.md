# multi-agent-framework

Schedule independent agent functions in dependency order.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python -m unittest -v
```

## Example

Use `run({"draft": (), "check": ("draft",)}, {"draft": lambda _: "tea", "check": lambda x: len(x["draft"])}, 2)`. Expected check result is 3. Synthetic functions cost zero API calls. Cycles fail before execution.

## Limitations

Trusted synchronous functions only. The step budget limits calls, not elapsed time or external costs. This runner provides no sandbox.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
