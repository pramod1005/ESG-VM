import { useEffect, useState } from "react";
import api from "../services/api";

function Dashboard() {

  const [requests, setRequests] = useState([]);

  useEffect(() => {
    loadRequests();
  }, []);

  const loadRequests = async () => {

    try {

      const response = await api.get(
        "/reprocessing-requests"
      );

      console.log(response.data);

      setRequests(
        response.data.requests
      );

    } catch (error) {

      console.log(
        error.response
      );

      console.log(
        error.message
      );

      console.log(
        error
      );
    }
  };

  const runReprocessing = async () => {

    try {

      const response = await api.post(
        "/run-reprocessing"
      );

      alert(
        response.data.message
      );

      loadRequests();

    } catch (error) {

      console.error(error);

      alert(
        "Reprocessing Failed"
      );
    }
  };

  return (
    <div>

      <h1>
        ESG Reprocessing Dashboard
      </h1>

      <button
        onClick={runReprocessing}
      >
        Run Reprocessing
      </button>

      <br />
      <br />

      <table border="1">
        <thead>
          <tr>
            <th>File</th>
            <th>Row</th>
            <th>Field</th>
            <th>Status</th>
          </tr>
        </thead>

        <tbody>

          {requests.map((item) => (

            <tr key={item.id}>
              <td>{item.file_name}</td>
              <td>{item.row_number}</td>
              <td>{item.fields_to_regenerate}</td>
              <td>{item.status}</td>
            </tr>

          ))}

        </tbody>

      </table>

    </div>
  );
}

export default Dashboard;