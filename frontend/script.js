const API_URL = "https://pakistan-trade-advisor-agent.vercel.app";

document
  .getElementById("query-form")
  .addEventListener("submit", async function (event) {
    event.preventDefault();

    const query = document.getElementById("query-input").value;
    const responseContainer = document.getElementById("response-text");
    const converter = new showdown.Converter();
    let fullResponse = "";

    responseContainer.innerHTML = "<p>Thinking...</p>";

    try {
      const response = await fetch(`${API_URL}/exports/query`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ query: query }),
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || "An error occurred");
      }

      const reader = response.body.getReader();
      const decoder = new TextDecoder();
      let buffer = "";

      function processText({ done, value }) {
        if (done) {
          return;
        }

        buffer += decoder.decode(value, { stream: true });
        const lines = buffer.split("\n");
        buffer = lines.pop();

        for (const line of lines) {
          if (line.startsWith("data: ")) {
            const jsonString = line.substring(6);
            if (jsonString) {
              try {
                const data = JSON.parse(jsonString);

                if (
                  data.status === "thinking" &&
                  responseContainer.innerHTML === "<p>Thinking...</p>"
                ) {
                  responseContainer.innerHTML = "";
                }

                if (data.status === "in_progress") {
                  fullResponse += data.content;
                  responseContainer.innerHTML =
                    converter.makeHtml(fullResponse);
                }

                if (data.status === "error") {
                  responseContainer.innerHTML = `<p>Error: ${data.content}</p>`;
                }
              } catch (e) {
                console.error("Failed to parse JSON:", jsonString);
              }
            }
          }
        }
        return reader.read().then(processText);
      }

      reader.read().then(processText);
    } catch (error) {
      responseContainer.innerHTML = `<p>Error: ${error.message}</p>`;
    }
  });
