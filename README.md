# wf-7k2x9

Remotion voxel short render project. Code and shot data only.

No game textures, character skins, or voice audio are stored in this
repository. The workflow downloads the official game client at render time
and extracts textures inside the runner, then discards the jar. A private
skin and voice can be supplied through the `WF_SKIN_B64` and `WF_VOICE_B64`
repository secrets (base64); without them the render uses the default skin
and a silent voice track.

Run: Actions tab, workflow `wf`, Run workflow. The rendered mp4 is
uploaded as the `render` artifact.
