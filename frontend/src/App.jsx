import { useEffect, useState } from "react";
import "./App.css";

function App() {

  const [tarefas, setTarefas] = useState([]);
  const [titulo, setTitulo] = useState("");



  // =========================
  // CARREGAR TAREFAS
  // =========================

  async function carregarTarefas() {

    const response = await fetch(
      "http://localhost:8000/tarefas"
    );

    const data = await response.json();

    setTarefas(data);
  }



  useEffect(() => {

    carregarTarefas();

  }, []);




  // =========================
  // CRIAR TAREFA
  // =========================

  async function criarTarefa() {

    if (!titulo) return;

    await fetch(
      "http://localhost:8000/tarefas",
      {
        method: "POST",

        headers: {
          "Content-Type": "application/json",
        },

        body: JSON.stringify({
          titulo,
          descricao: "",
        }),
      }
    );

    setTitulo("");

    carregarTarefas();
  }




  // =========================
  // DELETAR TAREFA
  // =========================

  async function deletarTarefa(id) {

    try {

      const response = await fetch(
        `http://localhost:8000/tarefas/${id}`,
        {
          method: "DELETE",
        }
      );

      if (!response.ok) {

        throw new Error(
          "Erro ao deletar tarefa"
        );
      }

      setTarefas(
        tarefas.filter(
          (tarefa) => tarefa.id !== id
        )
      );

    } catch (error) {

      console.error(error);

      alert("Erro ao deletar tarefa");
    }
  }




  return (

    <div className="container">

      <div className="topo">

        <h1>LISTA DE TAREFAS</h1>

        <div className="form">

          <input
            type="text"
            placeholder="Digite uma tarefa..."
            value={titulo}
            onChange={(e) =>
              setTitulo(e.target.value)
            }
          />

          <button onClick={criarTarefa}>
            ADICIONAR
          </button>

        </div>

      </div>



      <div className="lista">

        {tarefas.map((tarefa) => (

          <div
            className="card"
            key={tarefa.id}
          >

            <div className="esquerda">

              <input type="checkbox" />

              <span>
                {tarefa.titulo}
              </span>

            </div>



            <div className="acoes">

              <button>
                ✏️
              </button>

              <button
                onClick={() =>
                  deletarTarefa(tarefa.id)
                }
              >
                🗑️
              </button>

            </div>

          </div>

        ))}

      </div>

    </div>
  );
}

export default App;