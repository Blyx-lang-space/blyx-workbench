# Blyx Workbench

Install any of these 100 workflow frameworks or 100 libraries individually. Each package contains its own Blyx implementation, API guide, license and example. The framework packages run domain-specific event protocols. The library packages provide reusable calculation and validation functions. [Browse frameworks](https://www.blyx-lang.space/frameworks) · [Browse libraries](https://www.blyx-lang.space/libraries) · [Blyx Nest](https://nest.blyx-lang.space)

Each package has its own repository in the Blyx organization. The directory links to the current source and tagged release for all 100 frameworks and 100 libraries. The examples in this repository reproduce their original 0.1.0 releases. To install the current Edition Review framework in an existing project, for example, run `nest add edition_review@0.3.0`. [Open the directory of individual projects](CATALOG.md).

<!-- blyx-repository-traffic -->
[![GitHub views, clones, stars and forks for blyx-workbench](https://raw.githubusercontent.com/Rahulchaube1/blyxxxx/refs/heads/codex/github-traffic/cards/blyx-workbench.svg)](https://github.com/Rahulchaube1/blyxxxx/blob/codex/github-traffic/README.md#blyx-workbench)

## Reject an out-of-date approval

An editor approves revision 3 after the author has submitted revision 4. The review framework keeps the newer draft in review. Try the built-in trace, then supply events of your own. Install the Nest client and Blyx CLI with their native-build prerequisites first. [Nest installation](https://nest.blyx-lang.space/install.html) · [Blyx compiler](https://www.blyx-lang.space/download)

```sh
nest demo edition_review@0.1.0
cd edition_review-demo
blyxc native-run main.blyx
blyxc native-run main.blyx -- submit 3 revise 4 approve 4 publish 4
```

The second command sequence requests review, replaces the draft, queues publication and announces the revision. Replacing `approve 4` with `approve 3` prints `reject` and exits with code 1. A malformed argument list exits with code 2. Embed the framework with `nest add edition_review@0.1.0` and call its step function from your application. A command is an instruction for your adapter. Your application supplies persistent storage, authentication, external I/O and idempotent delivery.

## Apply a library to your own input

```sh
nest add installment_piece@0.1.0
```

```blyx
use vendor::installment_piece::installment_piece;

fn main() {
    println!(installment_piece(100, 3, 0));
}
```

This prints 34. The three installments are 34, 33 and 33 in minor currency units. The package pages document inputs, sentinel values, and cases such as an installment index outside the schedule.

## Reproduce the checks

Run `python tools/check.py --compiler blyxc` from a checkout with Blyx 0.2.2 on PATH. Use `--package sequence_edit_distance` to build one module in isolation. The harness stages the same module layout as a Nest installation. It checks exact example output, transition cases, CLI success and rejection paths, and the expected numerical results. The `packages/`, `examples/`, and `checks/` directories contain Blyx code. Python handles test orchestration and the editor adapter uses JavaScript. [Design research](RESEARCH.md) · [Package guide](CATALOG.md)

## Maintainer

Rahul Chaube · [GitHub](https://github.com/Rahulchaube1) · [LinkedIn](https://www.linkedin.com/in/rahulchaube1) · [Blyx community](https://www.blyx-lang.space/community) · [GitHub Sponsors](https://github.com/sponsors/Rahulchaube1) · [Buy Me a Coffee](https://buymeacoffee.com/rahulchaube)
