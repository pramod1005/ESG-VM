import { useEffect, useState } from "react";
import api from "../services/api";

function CreateRequest() {

  const [fileName, setFileName] = useState("");
  const [rowNumber, setRowNumber] = useState("");
  const [overridePrompt, setOverridePrompt] = useState("");

  const [fields, setFields] = useState([]);

  const [availableFiles, setAvailableFiles] = useState([]);

  useEffect(() => {
    loadFiles();
  }, []);

  const loadFiles = async () => {

    try {

      const response = await api.get(
        "/available-files"
      );

      setAvailableFiles(
        response.data.files
      );

    } catch (error) {

      console.error(error);

    }
  };

  const handleCheckboxChange = (
    field
  ) => {

    if (fields.includes(field)) {

      setFields(
        fields.filter(
          (item) => item !== field
        )
      );

    } else {

      setFields([
        ...fields,
        field
      ]);

    }
  };

  const handleSubmit = async () => {

    try {

      await api.post(
        "/reprocessing-request",
        {
          file_name: fileName,
          row_number: parseInt(
            rowNumber
          ),
          fields_to_regenerate:
            fields,
          override_prompt:
            overridePrompt
        }
      );

      alert(
        "Request Created Successfully"
      );

      setFileName("");
      setRowNumber("");
      setOverridePrompt("");
      setFields([]);

    } catch (error) {

      console.error(error);

      alert(
        "Failed To Create Request"
      );
    }
  };

  return (

    <div>

      <h1>
        Create Reprocessing Request
      </h1>

      <br />

      <label>
        Select File
      </label>

      <br />

      <select
        value={fileName}
        onChange={(e) =>
          setFileName(
            e.target.value
          )
        }
      >
        <option value="">
          Select File
        </option>

        {availableFiles.map(
          (file) => (

            <option
              key={file}
              value={file}
            >
              {file}
            </option>

          )
        )}
      </select>

      <br />
      <br />

      <input
        type="number"
        placeholder="Row Number"
        value={rowNumber}
        onChange={(e) =>
          setRowNumber(
            e.target.value
          )
        }
      />

      <br />
      <br />

      <h3>
        Fields To Regenerate
      </h3>

      <label>
        <input
          type="checkbox"
          checked={fields.includes(
            "ESGHeadline"
          )}
          onChange={() =>
            handleCheckboxChange(
              "ESGHeadline"
            )
          }
        />
        ESGHeadline
      </label>

      <br />

      <label>
        <input
          type="checkbox"
          checked={fields.includes(
            "ESGSummary"
          )}
          onChange={() =>
            handleCheckboxChange(
              "ESGSummary"
            )
          }
        />
        ESGSummary
      </label>

      <br />

      <label>
        <input
          type="checkbox"
          checked={fields.includes(
            "ESGImpact"
          )}
          onChange={() =>
            handleCheckboxChange(
              "ESGImpact"
            )
          }
        />
        ESGImpact
      </label>

      <br />
      <br />

      <textarea
        rows="6"
        cols="60"
        placeholder="Override Prompt"
        value={overridePrompt}
        onChange={(e) =>
          setOverridePrompt(
            e.target.value
          )
        }
      />

      <br />
      <br />

      <button
        onClick={handleSubmit}
      >
        Create Request
      </button>

    </div>

  );
}

export default CreateRequest;