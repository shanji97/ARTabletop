# Project workflow

## Local project settings

| Location | Use |
| --- | --- |
| `C:/Users/Aleksander/Desktop/ARPool_Magistrska` | Primary working checkout. Git metadata and protected configuration have separate permissions. |
| `C:/Users/Aleksander/Desktop/yolov5` | Sibling checkout. Verify access, origin and revision. The detector uses the relative path below. |
| `C:/Users/Aleksander/Desktop/Hololens-project-application` | Sibling checkout. Its relationship to this project is unverified. |
| OneDrive `Magistrska/Backup` | Backup destination only. Do not use it as a worktree, source of truth, clone cache or experiment input. |
| `C:/workspace` and session temp | Candidate locations for worktrees, clones or scratch. Verify permissions. Prefer a stable writable cache for persistent clones. |
| `C:/home/agent/.codex/skills/remote-skills`, `C:/home/agent/.codex/.arcade-git/aggregate-skills` | Agent tooling roots. Keep thesis files within the project. |

## External repositories

| Repository | Relationship |
| --- | --- |
| `oculus-samples/Unity-DepthAPI` | Unity Package Manager dependency. Read the resolved commit from `Packages/packages-lock.json`. |
| `ultralytics/yolov5` | Pool loads `pix2pockets/yolov5` and separate weights at `pix2pockets/detection_model_weight/detection_model.pt`, relative to the detector's working directory. |
| `oculus-samples/Unity-PassthroughCameraApiSamples`, `danieloquelis/Unity-QuestVuforia` | References for camera access and registration. Include them in a refresh when relevant and approved. |

1. Once per work session, request approval for the relevant external repositories. State source, branch and destination. Use `git pull --ff-only` in existing approved reference clones after checking origin, branch and status. Clone missing approved references into a writable cache.
2. Compare verified upstream SHAs with the last verified SHAs. Report changed refs and project impact once per day during an active session. Include later discoveries in the next daily report. Use local references when access fails. No scheduler.
3. Keep lockfiles and runtime dependencies pinned until a deliberate upgrade passes its checks. Record relevant SHAs for reproducibility. The project's own `origin` is outside this routine. Pull it only when explicitly requested. Inspect current branch, configured upstream, local state and cached refs before any pull.

## Review and rollback

- Before editing, run `git status --short --branch` and `git ls-files -v -- <paths>`. Inspect relevant untracked and ignored files. Where `skip-worktree` or `assume-unchanged` hides differences, compare actual files with HEAD and preserve local edits and flags. State which version was tested.
- Choose the verified base for an uncertain change and check whether it needs uncommitted work. Use a separate worktree for a dirty checkout where available. Preserve public entry points, data formats and Unity asset bindings. Inspect scene or prefab, serialized fields, GUIDs and assemblies before Unity edits. Verify official version-specific docs and installed APIs for XR changes.
- Keep focused commits on the isolated branch when permitted. Provide base and head SHAs, merge target, diff summary, tests and gaps. Check target cleanliness before suggesting commands. The user handles merges. Recover an unmerged change using its isolated commit or AI-only patch. Use `git revert <commit>` for an ordinary merged AI commit. Identify AI-only edits before undoing uncommitted work.

## Verification

- On Windows create environments with `py -3.14 -m venv <path>` and invoke `Scripts/python.exe` directly. Use one OpenCV distribution per environment. Keep Harmonies independent of legacy CUDA/YOLO. For pool changes verify wheel resolution, imports and a recorded offline run with the real model where available. Check actual CLI before using README examples.
- Run `py -3.14 -m unittest discover -s PoolSimulatorComponents/CameraAnalysis/tests -v` at the repo root. The Python workflow also compiles checked-in sources. For transport, test both runtimes using the same fixture and verify framing, units and transforms.
- For Unity, use the recorded editor version. Record the scene, component, Inspector bindings and Android permissions for integration checks. Report editor compilation, Android build, deployment and Quest behaviour separately.
- Compile the affected LaTeX entry point when available. Preserve verified citations and distinguish reproduced results, published results and hypotheses.
