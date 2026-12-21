# Data licence / Лицензия данных

The files in `data/` are copies of the open data of Vargov®Design and are licensed
under **Creative Commons Attribution 4.0 International (CC BY 4.0)** —
https://creativecommons.org/licenses/by/4.0/ — the same licence as the public
knowledge base https://github.com/vargov3-spec/vargov-ai-kb (its `LICENSE` file).

Attribution: **Vargov®Design**, https://vargov.ru

| file | source |
|---|---|
| `products.json` | `datasets/products.json` of the knowledge base (629 compositions, 8 languages) |
| `guides-*.json` | [Public configuration and workflow guides](https://github.com/vargov3-spec/vargov-ai-kb/tree/main/datasets/configurator-guides) from the knowledge base |
| max-plugin-guide.json | [Bilingual 3ds Max manual](integrations/3ds-max/) maintained by Vargov®Design |
| max-plugin-index.json | [Public plug-in catalogue](https://vargov.ru/en/3ds-max) with edition and preset availability. Model files and installer terms are separate. |
| `organization.jsonld` | `references/organization.jsonld` (schema.org Organization, Person, Store) |
| `brand-facts.json` | `references/brand-facts.json` — optional, copied only when it exists |
| `sketchfab-models.json` | `references/sketchfab-models.json` (code → published Sketchfab model) |
| `llms-en.txt`, `llms-ru.txt` | `en/llms.txt`, `llms.txt` of the knowledge base |
| `open-skus.json` | the configurator's public file, served at https://vargov.design/open-skus.json |
| `llms-configurator.txt` | the configurator's `llms.txt`, served at https://vargov.design/llms.txt |
| `ceramics.json` | the ceramic collection published at https://vargov.ru/en/ceramics — group membership only (ceramic / ceramic with glass or crystal / ceramic or opaque white glass), from the brand's own material marking |
| `ready-3d.json` | [Public 3D library](https://vargov.design/3d/) layout metadata and links. The package does not include the linked photographs or 3D assets. |
| `manifest.json` | written by `scripts/update-data.mjs`: source path, size and sha256 of every copy |

Prices are quoted per project. Element sizes are configuration choices. Overall dimensions depend
on the chosen layout except for the dimensions specified for fixed products.

---

Файлы в `data/` — копии открытых данных Vargov®Design под лицензией
**Creative Commons Attribution 4.0 International (CC BY 4.0)**, той же, что у публичной
базы знаний https://github.com/vargov3-spec/vargov-ai-kb. Указание авторства:
**Vargov®Design**, https://vargov.ru. Стоимость рассчитывается по заявке. Размеры элементов доступны
для подбора. Габариты зависят от расстановки, у готовых изделий они заданы заранее.
