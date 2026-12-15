# SRIDOC · Handwritten form inspection

A form model can identify a question and an answer on the same page and still pair them incorrectly. SRIDOC lets you inspect the box and label assigned to each token, the spans the model groups into entities, and the question–answer pairs it predicts. The Streamlit app can replay saved results locally or submit a new image to an external inference service.

[Explore the saved forms](#two-forms-in-the-sample-archive) · [Run the app](#run-the-app) · [Connect inference](#process-a-new-form) · [Response format](#how-to-read-a-prediction)

![Token layouts of the two bundled forms, reconstructed from their saved bounding boxes and label IDs](docs/images/saved-form-token-layouts.png)

*The figure reconstructs the two saved layouts using only token boxes and predicted labels. It omits zero-area boxes and groups beginning and continuation labels by entity type.*

## Two forms in the sample archive

| History entry | Token labels | Header entities | Question entities | Answer entities | Predicted pairs |
| --- | ---: | ---: | ---: | ---: | ---: |
| [16:55:34](history_results/hr_2024-02-01_16-55-34.json) | 512 | 2 | 12 | 11 | 1 |
| [17:00:11](history_results/hr_2024-02-01_17-00-11.json) | 512 | 1 | 8 | 6 | 2 |

The first form has more decoded questions and answers, yet fewer predicted links. That distinction is why the interface shows entity counts and relation pairs separately. Counts describe model output on two examples. Measuring precision or recall would require independently labeled forms and a matching rule for predicted spans and pairs.

Run this from the repository root to reproduce the table using only the Python standard library.

```sh
python3 - <<'PYTHON'
from collections import Counter
from pathlib import Path
import json

for path in sorted(Path("history_results").glob("hr_*.json")):
    record = json.loads(path.read_text())
    types = Counter(kind for kind, _ in record["decoded_entities"])
    print(path.stem, len(record["token_labels"]), types["HEADER"],
          types["QUESTION"], types["ANSWER"], len(record["decoded_pred_relations"]))
PYTHON
```

## Run the app

Use Python 3.12 and run these commands from the repository root. The views load the logo and saved results using paths relative to the working directory.

```sh
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install 'streamlit==1.49.1' requests pillow pandas numpy -r requirements.txt
python -m streamlit run app.py
```

On Windows, activate the environment with `.venv\Scripts\activate`. Open the local address printed by Streamlit and choose **History**. Select a saved result to inspect its annotated image, token counts, entities and relations. This path works offline once dependencies are installed. [App entry point](app.py) · [Saved results](history_results)

## Process a new form

In **Home**, choose a JPG or PNG and select **Process this Image**. The app sends a multipart upload in the `file` field to the `/submit-doc` URL set in the Home view. A compatible inference service must be reachable for this step. Use a form you can share with that service.

![Form image upload, remote inference and local result storage](docs/images/form-extraction-workflow.svg)

After a successful response, the result view draws boxes on the image, displays the entity and relation tables, and writes a timestamped JPEG and JSON pair to `history_results/`. History reads that shared server directory. The saved predictions come from the backend response. Changes made in the on-screen table editors are transient. [Upload handler](Views/Home.py) · [Result renderer and writer](utils/results_generator.py) · [History reader](Views/History.py)

## How to read a prediction

| Backend field | Decoded shape | Meaning in the interface |
| --- | --- | --- |
| `bboxes` and `token_labels` | A batch of coordinate arrays and a flat list of label IDs | The renderer pairs the first box array with the label sequence to draw the overlay. |
| `entities` | Rows of `[start, end, label]` | Span boundaries and entity labels used for counts. |
| `decoded_entities` | Rows of `[entity_type, text]` | Readable headers, questions and answers. |
| `decoded_pred_relations` | Rows of `[question, answer]` | Predicted associations displayed in the relations table. |

The live HTTP response wraps each of these five values in a JSON-encoded string. The saved history entry stores the decoded arrays and adds `uploaded_image_path`. A client that supplies arrays directly in the live response will fail at the decoder even though arrays are correct in a history file.

The model uses a 0–1000 coordinate grid. An x-coordinate of 250 on an 800-pixel-wide image is drawn at pixel 200. Label 0 means outside an entity. Labels 1–2 mark a header, 3–4 a question, and 5–6 an answer, with separate IDs for the beginning and continuation of each span. Multiple token positions can share a box, so the number of visible rectangles can differ from the token count. [Box transformation](utils/display_entities.py) · [Label mapping and decoding](utils/results_generator.py)

## Evaluation scope

For a manual smoke test, open **History**, switch between both bundled entries and compare their relation tables with the counts above. The repository includes no automated application test suite. **Dashboard** and **Analysis** plot illustrative values defined in their view modules. The saved form records are the reproducible examples for inspecting actual predictions. [Dashboard data](Views/Dashboard.py) · [Analysis data](Views/Data.py)

Released under the [MIT License](LICENSE).
