// Split-deployment settings for the temporary demonstration.
// Leave both values empty when the app serves its own frontend on Render.
// For a separately hosted frontend, replace them with the backend URLs, e.g.:
//   apiBaseUrl: "https://inn-good-hands-agent.onrender.com",
//   wsBaseUrl: "wss://inn-good-hands-agent.onrender.com"
// No credentials belong here; the AI key stays on the backend only.
window.INN_GOOD_HANDS_CONFIG = {
  apiBaseUrl: "",
  wsBaseUrl: ""
};
