/* Page detail jour */
(async function () {
      const q = ORYVANEO.parseQuery();
      const dayNum = Number(new URLSearchParams(location.search).get("day") || "1");
      const qs =
        "city=" +
        q.city +
        "&interest=" +
        q.interest +
        "&from=" +
        q.from +
        "&depart_at=" +
        encodeURIComponent(q.depart_at || "") +
        "&return_at=" +
        encodeURIComponent(q.return_at || "");
      const resultsHref = "/results?" + qs;
      document.getElementById("nav-results").href = resultsHref;
      document.getElementById("crumb-results").href = resultsHref;
      document.getElementById("btn-back").href = resultsHref;

      try {
        const quote = await ORYVANEO.fetchQuote(q);
        const d =
          quote.day_plans.find(function (x) {
            return x.day === dayNum;
          }) || quote.day_plans[0];

        document.getElementById("crumb-day").textContent =
          "Jour " + d.day + " · " + quote.city_label;
        document.getElementById("title").textContent = d.title;
        document.getElementById("score-badge").textContent = "Jour " + d.day;
        document.getElementById("subtitle").textContent =
          d.activities.length +
          " activités · " +
          ORYVANEO.eur(d.activities_total_eur) +
          " · ordre optimisé";
        document.getElementById("visual-caption").textContent =
          quote.city_label + " · Jour " + d.day;
        document.getElementById("p-pois").textContent = String(d.activities.length);
        document.getElementById("p-act-cost").textContent = ORYVANEO.eur(d.activities_total_eur);
        document.getElementById("p-walk").textContent =
          "~" + String(d.walk_km).replace(".", ",") + " km";
        document.getElementById("p-time").textContent = d.visit_minutes + " min";
        document.getElementById("poi-blocks").innerHTML = d.activities
          .map(function (a, i) {
            const price =
              a.price_eur > 0 ? ORYVANEO.eur(a.price_eur) : "Gratuit";
            return (
              '<div class="block"><h3>' +
              (i + 1) +
              ". " +
              a.name +
              "</h3><p>" +
              a.tip +
              " · ~" +
              a.minutes +
              " min · <span class=\"mono\">" +
              price +
              "</span> · " +
              a.kind +
              "</p></div>"
            );
          })
          .join("");
        document.title = "ORYVANEO - Jour " + d.day + " · " + quote.city_label;
      } catch (e) {
        document.getElementById("title").textContent = "Erreur de chargement";
      }
    })();
