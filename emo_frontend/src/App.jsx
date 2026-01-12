import Webcam from "./components/Webcam";

function App() {
  const handleResult = (data) => {
    console.log("Emotion result:", data);
    alert(`Emotion: ${data.emotion}\nSongs: ${data.songs.join(", ")}`);
  };

  return (
    <div>
      <h1>Emotion Based Music Player</h1>
      <Webcam onResult={handleResult} />
    </div>
  );
}

export default App;