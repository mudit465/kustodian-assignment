"use client";

import { useState } from "react";

export default function Home() {
  const [url, setUrl] = useState("");
  const [goal, setGoal] = useState("");
  const [job, setJob] = useState<any>(null);
  const [logs, setLogs] = useState<string[]>([]);
  const [result, setResult] = useState<string[]>([]);
  const [screenshot, setScreenshot] = useState("");

  const createJob = async () => {
    setLogs([]);
    setJob(null);
    setResult([]);
    setScreenshot("");

    const response = await fetch("http://127.0.0.1:8000/jobs", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        url,
        goal,
      }),
    });

    const data = await response.json();
    setJob(data);

    const ws = new WebSocket(`ws://127.0.0.1:8000/ws/${data.id}`);

    ws.onmessage = async (event) => {
      const message = JSON.parse(event.data);

      setLogs((prev) => [...prev, message.message]);

      if (message.type === "job.completed") {
        const res = await fetch(
          `http://127.0.0.1:8000/jobs/${data.id}`
        );

        const finalJob = await res.json();

        setJob(finalJob);

        if (finalJob.result) {

          setResult(JSON.parse(finalJob.result));
        }
        if (finalJob.screenshot) {
  setScreenshot(
    `http://127.0.0.1:8000/static/${finalJob.screenshot}`
  );
}

        ws.close();
      }
    };
  };

  return (
    <main className="min-h-screen p-10">
      <h1 className="text-3xl font-bold mb-6">
        Browser Automation Job Runner
      </h1>

      <div className="flex flex-col gap-4 max-w-xl">
        <input
          className="border p-3 rounded"
          placeholder="Enter website URL"
          value={url}
          onChange={(e) => setUrl(e.target.value)}
        />

        <input
          className="border p-3 rounded"
          placeholder="Enter automation goal"
          value={goal}
          onChange={(e) => setGoal(e.target.value)}
        />

        <button
          onClick={createJob}
          className="bg-black text-white p-3 rounded"
        >
          Start Job
        </button>
      </div>

      {job && (
        <div className="mt-8 border p-4 rounded">
          <h2 className="text-xl font-semibold">Job Info</h2>
          <p>ID: {job.id}</p>
          <p>Status: {job.status}</p>
        </div>
      )}

      {logs.length > 0 && (
        <div className="mt-8 border p-4 rounded">
          <h2 className="text-xl font-semibold mb-4">Live Logs</h2>

          <div className="flex flex-col gap-2">
            {logs.map((log, index) => (
              <div key={index} className="border p-2 rounded">
                {log}
              </div>
            ))}
          </div>
        </div>
      )}

      {result.length > 0 && (
        <div className="mt-8 border p-4 rounded">
          <h2 className="text-xl font-semibold mb-4">
            Extracted Results
          </h2>

          <ul className="list-disc pl-6">
            {result.map((item, index) => (
              <li key={index}>{item}</li>
            ))}
          </ul>
        </div>
      )}
      {screenshot && (

  <div className="mt-8 border p-4 rounded">

    <h2 className="text-xl font-semibold mb-4">

      Screenshot

    </h2>

    <img
src={screenshot}

  alt="Automation Screenshot"

  className="rounded border w-full max-w-3xl"

/>

  </div>

)}
    </main>

  );
}