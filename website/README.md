# website

Static Vite and TypeScript site for this study. `build/project_data.py` writes public/data.json from validated results only; `build/check_projection.py` compares dist/data.json back to claims.json and results/; `tools/check_export.py` checks an exported case card. Design notes are in UI-SPEC.md and UNSLOP_REVIEW.md.

```
npm ci
npm run build     # SITE_BASE sets the base path, default ./
npm run check
npm run preview   # 127.0.0.1 only
```
