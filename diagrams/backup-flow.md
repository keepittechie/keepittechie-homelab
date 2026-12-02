# Backup and Restore Flow

This diagram separates backup creation from the restore testing that proves recovery is possible.

> [!TIP]
> Read left to right: workloads create protection copies, storage retains them, and a controlled restore test produces evidence.

## Diagram

![Sanitized homelab backup and restore flow](backup-flow.svg)

| Format | Best For |
|---|---|
| [SVG](backup-flow.svg) | Crisp reading in the browser |
| [PNG](backup-flow.png) | Slides, posts, and video production |
| [Mermaid source](backup-flow.mmd) | Text-based editing and version control |
| [Excalidraw](backup-flow.excalidraw) | Visual editing and annotation |

## How to Read This

VM and container backups, application-data copies, and storage snapshots protect different failure modes. The paths converge at a restore test because a completed job is not the same as a proven recovery.

## Key Takeaways

- Snapshots are useful rollback points, but they are not independent backups.
- Important data needs retention outside the workload that created it.
- Restore evidence closes the loop and exposes missing dependencies early.

## Public-Safe Notes

- Storage names, retention periods, encryption details, and capacities are omitted.
- The diagram describes protection layers, not the live backup schedule.
