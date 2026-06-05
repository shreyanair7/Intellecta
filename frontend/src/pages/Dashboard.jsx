import { useEffect, useState } from "react";
import axios from "axios";
import { useNavigate } from "react-router-dom";

function Dashboard() {

  const navigate = useNavigate();

  const [file, setFile] = useState(null);

  const [documents, setDocuments] =
    useState([]);

  const fetchDocuments =
    async () => {

      const response =
        await axios.get(
          "http://127.0.0.1:8000/documents"
        );

      setDocuments(
        response.data
      );
    };

  useEffect(() => {

    fetchDocuments();

  }, []);

  const handleUpload =
    async () => {

      if (!file) {

        alert(
          "Select a file first"
        );

        return;
      }

      const formData =
        new FormData();

      formData.append(
        "file",
        file
      );

      await axios.post(
        "http://127.0.0.1:8000/upload",
        formData
      );

      alert(
        "Upload Successful"
      );

      fetchDocuments();
    };

  const handleLogout =
    () => {

      localStorage.removeItem(
        "loggedIn"
      );

      navigate("/login");
    };

  return (
    <div>

      <h1>
        Intellecta Dashboard
      </h1>

      <input
        type="file"
        onChange={(e) =>
          setFile(
            e.target.files[0]
          )
        }
      />

      <br /><br />

      <button
        onClick={handleUpload}
      >
        Upload
      </button>

      <h2>
        Uploaded Documents
      </h2>

      <ul>

        {documents.map(
          (doc) => (

            <li key={doc.id}>
              {doc.filename}
            </li>

          )
        )}

      </ul>

      <br />

      <button
        onClick={handleLogout}
      >
        Logout
      </button>

    </div>
  );
}

export default Dashboard;