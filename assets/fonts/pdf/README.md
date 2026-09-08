# Archivo for the CV

The PDF embeds Archivo, the same font family as the website. These static TrueType instances are derived from the official [Archivo variable fonts](https://github.com/google/fonts/tree/main/ofl/archivo), using fontTools 4.62.0. They retain the parent directory’s SIL Open Font License.

- Archivo-Regular.ttf: roman, weight 400, width 100.
- Archivo-Bold.ttf: roman, weight 700, width 100.
- Archivo-Italic.ttf: italic, weight 400, width 100.

The roman source is `../Archivo.ttf`; the italic source is `Archivo-Italic[wdth,wght].ttf` from the upstream repository. Both use `fontTools.varLib.instancer.instantiateVariableFont` with `updateFontNames=True` to produce static instances. PDF generation embeds these checked-in fonts without a network request or fontTools dependency. This directory is excluded from Jekyll’s output because the fonts are embedded in the downloadable PDF itself.
