# Axle Agent Plan

- Job: Run and artifact persistence test
- Repository: https://github.com/Mridul009/lister.git
- Base branch: main

## Deterministic MVP steps

1. Acquire the repository into the worker workspace.
2. Record repository metadata and job context.
3. Produce a deterministic plan and result artifact.
4. Optionally run the provided test command.
5. Mark the job PR-ready for human review.

## Requested task

Exercise the new run-claim-artifact flow and open a deterministic PR.
