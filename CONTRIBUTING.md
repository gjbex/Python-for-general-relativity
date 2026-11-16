# Contributing

Contributions are welcome.

Please use the following workflow:

1. Open an issue or discuss the proposed change with the maintainer.
1. Create a branch for your work.
1. Keep changes focused on one topic.
1. Update documentation when examples, setup instructions, or schedules change.
1. Submit a pull request.


## Training Material

When contributing examples or exercises, make sure they are easy for
participants to run and that required software, data, and commands are
documented close to the files that need them.

Follow the notebook and notation contract in
[`docs/conventions.md`](docs/conventions.md) and the module definition of done
in [`IMPLEMENTATION_PLAN.md`](IMPLEMENTATION_PLAN.md). In particular:

- define physical assumptions, symbols, units and valid domains;
- include an analytical limit, invariant or independent numerical check where
  possible;
- keep starter exercises and complete explained solutions separate;
- do not commit generated notebook outputs unless they are deliberately part
  of the teaching material;
- run `pixi run test` and `pixi run validate-notebooks` before submitting
  changes to implemented modules.
