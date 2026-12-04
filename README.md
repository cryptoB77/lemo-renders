# lemo-renders

Render jobs for code-drawn video segments. GitHub Actions renders the **picture only**, split into parallel slices, and joins them. Sound, narration and finishing happen elsewhere.

Drawing code comes from the [Lemo-Opuscar](https://github.com/lemomo-ai/lemo-opuscar) library (by Lemomo / LemoLab), cloned at run time; nothing from the library is stored here.

- `.github/workflows/render.yml`: the render workflow (Actions tab, "render", Run workflow).
- `tools/shard.mjs`: renders one slice of frames.
- `films/<name>/`: a film's picture code while it renders; removed after delivery.


## Order of work (rule, 2026-12-04)
Download the picture, check it (frame count, look at a frame), deliver it, and only then run the cleanup workflow. Never clean up in the same step as the download; if a download fails, stop and fix it first.
- `.github/workflows/render-py.yml`: same job for Python films (`films/<name>/render2.py all A B`, frames under `$FILM_ROOT/frames`).
