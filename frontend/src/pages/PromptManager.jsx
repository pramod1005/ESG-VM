import { useEffect, useState } from "react";
import api from "../services/api";

function PromptManager() {

  const [currentPrompt, setCurrentPrompt] =
    useState("");

  const [newInstruction, setNewInstruction] =
    useState("");

  useEffect(() => {

    loadPrompt();

  }, []);

  const loadPrompt = async () => {

    try {

      const response = await api.get(
        "/prompt"
      );

      setCurrentPrompt(
        response.data.prompt
      );

    } catch (error) {

      console.error(error);

      alert(
        "Failed To Load Prompt"
      );
    }
  };

  const appendPrompt = async () => {

    if (
      !newInstruction.trim()
    ) {

      alert(
        "Please Enter An Instruction"
      );

      return;
    }

    try {

      const response =
        await api.post(
          "/prompt",
          {
            instruction:
              newInstruction
          }
        );

      alert(
        response.data.message
      );

      setNewInstruction("");

      loadPrompt();

    } catch (error) {

      console.error(error);

      alert(
        "Failed To Update Prompt"
      );
    }
  };

  const savePrompt = async () => {

  try {

    const response =
      await api.put(
        "/prompt",
        {
          instruction:
            currentPrompt
        }
      );

    alert(
      response.data.message
    );

    loadPrompt();

  } catch (error) {

    console.error(error);

    alert(
      "Failed To Save Prompt"
    );
  }
};
  return (

    <div
      style={{
        padding: "20px"
      }}
    >

      <h1>
        Prompt Management
      </h1>

      <br />

      <h3>
        Current Active Prompt
      </h3>

      <textarea
        rows="20"
        cols="100"
        value={currentPrompt}
        onChange={(e) =>
          setCurrentPrompt(
            e.target.value
          )
        }
      />

      <br />
      <br />
      <button
       onClick={savePrompt}
       >
        Save Prompt Changes
       </button>
       <br />
       <br />
       
      <h3>
        New Instruction
      </h3>

      <textarea
        rows="8"
        cols="100"
        placeholder={
          "Enter New Prompt Instruction"
        }
        value={newInstruction}
        onChange={(e) =>
          setNewInstruction(
            e.target.value
          )
        }
      />

      <br />
      <br />

      <button
        onClick={appendPrompt}
      >
        Append Prompt
      </button>

    </div>
  );
}

export default PromptManager;