# Known issues and limitations

- No in-game sign-off for the current edition. Prior upstream bug reports and earlier test sessions do not establish the state of this build. Historical investigation is in docs/outstanding-bugs.md and docs/bug-code-findings.md in source.
- Base FSMP remains required. An overlay can supersede hand-edited defaults and Settle.ini. Back up and compare overrides. The installer does not migrate existing settings or detect CPU capabilities.
- Furniture without usable collision may produce no seat response. Primitive shapes and skirt classification can require per-outfit overrides. Horse and general scenery collision are outside Settle's scope. Settle is inactive in VR.
- Motion recovery cannot cover every animation, skeleton, physics file or clipping case. A competing plugin can replace or interfere with the same code.
- The game may fail to start on an unsupported CPU or mismatched runtime. Restore the previous profile before investigating. See [support](SUPPORT.md).
