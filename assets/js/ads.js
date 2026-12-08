/* Family Rights Atlas — ad loader. Adsterra wired 5 Dec 2026 (site 6255127).
   page-top = 728x90 banner · page-bottom = 300x250 banner + Native banner
   (below content). Wave 3 (7 Dec 2026): results = 300x250 banner under the
   homepage checker results · in-content = 300x250 banner after the intro
   on guide pages — same existing key, no new units, no popunder/social bar.
   Empty slots remove themselves — nothing shows. */
window.ADS_CONFIG = {
  slots: {
    "page-top": "<script>atOptions={'key':'85ac2d7a06cda975076ac7971bb961be','format':'iframe','height':90,'width':728,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/85ac2d7a06cda975076ac7971bb961be/invoke.js\"></script>",
    "page-bottom": "<script>atOptions={'key':'85ac2d7a06cda975076ac7971bb961be','format':'iframe','height':250,'width':300,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/85ac2d7a06cda975076ac7971bb961be/invoke.js\"></script><script async fetchpriority=\"high\" data-cfasync=\"false\" src=\"https://bauval.org/21/85ac2d7a06cda975076ac7971bb961be/invoke.js\"></script><div id=\"container-85ac2d7a06cda975076ac7971bb961be\"></div>",
    "results": "<script>atOptions={'key':'85ac2d7a06cda975076ac7971bb961be','format':'iframe','height':250,'width':300,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/85ac2d7a06cda975076ac7971bb961be/invoke.js\"></script>",
    "in-content": "<script>atOptions={'key':'85ac2d7a06cda975076ac7971bb961be','format':'iframe','height':250,'width':300,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/85ac2d7a06cda975076ac7971bb961be/invoke.js\"></script>"
  }
};
(function () {
  var cfg = window.ADS_CONFIG || { slots: {} };
  function fill(slot) {
    var code = cfg.slots[slot.getAttribute("data-slot")];
    if (!code) return false;
    var label = document.createElement("div");
    label.className = "ad-label";
    label.textContent = "Advertisement";
    slot.appendChild(label);
    var box = document.createElement("div");
    box.innerHTML = code;
    slot.appendChild(box);
    /* Adsterra codes are script tags — re-run them so they execute */
    box.querySelectorAll("script").forEach(function (old) {
      var s = document.createElement("script");
      for (var i = 0; i < old.attributes.length; i++) {
        s.setAttribute(old.attributes[i].name, old.attributes[i].value);
      }
      s.textContent = old.textContent;
      old.replaceWith(s);
    });
    slot.classList.add("filled");
    return true;
  }
  function run() {
    document.querySelectorAll(".ad-slot[data-slot]").forEach(function (slot) {
      /* The 728x90 leader is display:none at <=760px — don't inject (and
         execute) a banner that can never be seen on phones. */
      if (slot.getAttribute("data-slot") === "page-top" &&
          window.matchMedia("(max-width:760px)").matches) { slot.remove(); return; }
      if (!fill(slot)) {
        /* No code yet: remove the empty slot so no blank box ever shows */
        setTimeout(function () { slot.remove(); }, 4500);
      }
    });
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", run);
  } else { run(); }
})();
