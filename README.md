# lemo-renders

Render jobs for code-drawn video segments. GitHub Actions renders the **picture only**, split into parallel slices, and joins them. Sound, narration and finishing happen elsewhere.

Drawing code comes from the [Lemo-Opuscar](https://github.com/lemomo-ai/lemo-opuscar) library (by Lemomo / LemoLab), cloned at run time; nothing from the library is stored here.

- `.github/workflows/render.yml`: the render workflow (Actions tab, "render", Run workflow).
- `tools/shard.mjs`: renders one slice of frames.
- `films/<name>/`: a film's picture code while it renders; removed after delivery.
