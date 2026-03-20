# Axle Agent Plan

- Job: Full GitHub MVP test run after worker patch
- Repository: https://github.com/Mridul009/lister.git
- Base branch: main

## Deterministic MVP steps

1. Acquire the repository into the worker workspace.
2. Record repository metadata and job context.
3. Produce a deterministic plan and result artifact.
4. Optionally run the provided test command.
5. Mark the job PR-ready for human review.

## Requested task

Run the full deterministic GitHub MVP flow: clone the configured repository, generate artifacts, commit them, push a branch, and open a pull request.
