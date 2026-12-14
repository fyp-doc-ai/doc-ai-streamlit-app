# SRIDOC form inspection app

SRIDOC is a Streamlit interface for inspecting handwriting extraction results. Upload a form image to see which words a document model labeled as headers, questions or answers, then inspect the predicted question–answer pairs alongside the marked-up image. The repository includes two saved examples that you can explore locally before connecting an inference service.

![SRIDOC workflow from form upload to external inference, result inspection and a local history entry](docs/images/form-extraction-workflow.svg)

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

1. In **Home**, choose a JPG or PNG and check its preview.
2. Select **Process this Image**. The Streamlit server sends the image to the external `/submit-doc` URL configured directly in the Home view. Live processing requires a reachable, compatible backend. Use a sample form that can be shared with that service.
3. Review the token-label chart, labeled bounding boxes, decoded entities and question–answer table. Successful runs write a timestamped JPEG and JSON pair under `history_results/` on the Streamlit host. The History view reads from that shared directory. Edits made in the table widgets do not update the saved predictions.

The backend receives a multipart upload in the `file` field. The result renderer expects an HTTP 200 JSON object whose `decoded_pred_relations`, `entities`, `bboxes`, `token_labels` and `decoded_entities` fields are themselves JSON-encoded strings. The box renderer scales coordinates from a 0–1000 grid to the uploaded image dimensions. [Upload handler](Views/Home.py) · [Response decoder and history writer](utils/results_generator.py) · [Box renderer](utils/display_entities.py)

## Explore and verify

**Dashboard** and **Analysis** visualize example data defined in the views. Their values illustrate the charts and should not be cited as measured model performance. The feedback form shows an acknowledgement, and the download page presents a version selector. Feedback storage and APK delivery are unimplemented.

The repository has no automated test suite. For a repeatable manual check, start the app, open **History**, and switch between the two bundled entries. Each should show an image and its predicted relations without submitting a document. [History view](Views/History.py) · [Dashboard data](Views/Dashboard.py) · [Analysis data](Views/Data.py)

Released under the [MIT License](LICENSE).
