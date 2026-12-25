(function () {
  var root = document.getElementById("lo-suri");
  if (!root) return;
  var panel = document.getElementById("lo-suri-panel");
  var launcher = document.getElementById("lo-suri-launcher");
  var startBtn = document.getElementById("lo-suri-start");
  var cancelBtn = document.getElementById("lo-suri-cancel");
  var loaded = false, loading = false;
  var CONSENT_KEY = "lo-suri-consent";

  function togglePanel(open) {
    panel.hidden = !open;
    launcher.setAttribute("aria-expanded", String(open));
  }
  launcher.addEventListener("click", function () { togglePanel(panel.hidden); });
  cancelBtn.addEventListener("click", function () { togglePanel(false); });

  function waitForToggle(cb) {
    var tries = 0;
    var timer = setInterval(function () {
      var btn = document.querySelector(".chat-window-toggle");
      if (btn) { clearInterval(timer); cb(btn); }
      else if (++tries > 100) clearInterval(timer);
    }, 100);
  }

  async function startChat(auto) {
    if (loaded) return;
    if (loading) return;
    loading = true;
    if (!auto) sessionStorage.setItem(CONSENT_KEY, "1");
    startBtn.disabled = true;
    startBtn.textContent = "Suri startet …";
    try {
      var link = document.createElement("link");
      link.rel = "stylesheet";
      link.href = "https://cdn.jsdelivr.net/npm/@n8n/chat/dist/style.css";
      document.head.appendChild(link);
      var mod = await import("https://cdn.jsdelivr.net/npm/@n8n/chat/dist/chat.bundle.es.js");
      mod.createChat({
        webhookUrl: "https://flow.cogneon.io/webhook/d1792728-0f5f-4bd1-9e2c-fb6e9cb55381/chat",
        mode: "window",
        loadPreviousSession: true,
        defaultLanguage: "de",
        initialMessages: ["Hallo, wie kann ich dir helfen?"],
        style: {
          "--chat--color-primary": "#ff6600",
          "--chat--color-primary-shade-50": "#e65c00",
          "--chat--color-primary-shade-100": "#cc5200",
          "--chat--color-secondary": "#ff6600",
          "--chat--color-secondary-shade-50": "#e65c00"
        },
        i18n: {
          de: {
            title: "Ich bin Suri 👋",
            subtitle: "Dein interaktiver lernOS Assistent",
            inputPlaceholder: "Frag mich etwas zu lernOS ...",
            getStarted: "Gespräch starten",
            closeButtonTooltip: "Chat schließen"
          }
        }
      });
      loaded = true;
      togglePanel(false);
      launcher.hidden = true;
      waitForToggle(function (btn) { btn.click(); });
    } catch (err) {
      loading = false;
      startBtn.disabled = false;
      startBtn.textContent = "Chat starten";
      launcher.hidden = false;
      togglePanel(true);
      var msg = document.getElementById("lo-suri-error");
      if (!msg) {
        msg = document.createElement("p");
        msg.id = "lo-suri-error";
        msg.className = "lo-suri__error";
        panel.appendChild(msg);
      }
      msg.textContent = "Der Chat konnte nicht geladen werden. Bitte versuche es später erneut.";
    }
  }
  startBtn.addEventListener("click", function () { startChat(false); });
  if (sessionStorage.getItem(CONSENT_KEY) === "1") {
    launcher.hidden = true;
    togglePanel(false);
    startChat(true);
  }
})();
