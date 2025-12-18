import { useState } from "react";
import axios from "axios";


function App() {
const [input, setInput] = useState("");
const [response, setResponse] = useState("");


const sendMessage = async () => {
const res = await axios.post("http://localhost:8000/chat", {
message: input,
});
setResponse(res.data.response);
};
return (
<div style={{ padding: "40px" }}>
<h2>Weather Assistant</h2>
<input
value={input}
onChange={(e) => setInput(e.target.value)}
placeholder="Ask weather of a city"
/>
<button onClick={sendMessage}>Send</button>
<p>{response}</p>
</div>
);
}


export default App;