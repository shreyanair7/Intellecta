import { Link } from "react-router-dom";

function Home() {
  return (
    <div>
      <h1>INTELLECTA</h1>

      <p>AI Knowledge Assistant using RAG</p>

      <Link to="/login">
        <button>Login</button>
      </Link>

      <Link to="/register">
        <button>Register</button>
      </Link>
    </div>
  );
}

export default Home;