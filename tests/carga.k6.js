// Carga local contra a porta HTTP: p95 e erro sob teto (k6 gratuito).
import http from "k6/http";
import { check } from "k6";

export const options = {
  vus: 5,
  duration: "20s",
  thresholds: {
    http_req_duration: ["p(95)<300"],
    http_req_failed: ["rate<0.05"],
  },
};

export default function () {
  const resposta = http.post(
    "http://127.0.0.1:8765/mcp",
    JSON.stringify({ jsonrpc: "2.0", id: 1, method: "ping" }),
    {
      headers: {
        "Content-Type": "application/json",
        Accept: "application/json, text/event-stream",
        Authorization: `Bearer ${__ENV.MCP_SEM_REBINDING_TOKEN}`,
      },
    },
  );
  check(resposta, { "sem 5xx": (r) => r.status < 500 });
}
