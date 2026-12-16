/* Page resultats / devis */
(async function () {
      const q = ORYVANEO.parseQuery();
      const interestLabel = ORYVANEO.interestLabels[q.interest] || q.interest;
      const fromLabel = ORYVANEO.fromLabels[q.from] || q.from;

      document.getElementById("ctx-edit").href =
        "/?city=" +
        q.city +
        "&interest=" +
        q.interest +
        "&from=" +
        q.from +
        "&depart_at=" +
        encodeURIComponent(q.depart_at || "") +
        "&return_at=" +
        encodeURIComponent(q.return_at || "");

      const root = document.getElementById("results-list");
      try {
        const quote = await ORYVANEO.fetchQuote(q);
        document.getElementById("ctx-city").textContent =
          quote.city_label + " (" + quote.city_postal + ")";
        document.getElementById("ctx-meta").textContent =
          quote.days +
          " jours · " +
          interestLabel +
          " · " +
          quote.from_label +
          " (" +
          quote.from_postal +
          ")";

        document.getElementById("cost-panel").hidden = false;
        document.getElementById("cost-transport").textContent = ORYVANEO.eur(
          quote.costs.transport_eur,
        );
        document.getElementById("cost-activities").textContent = ORYVANEO.eur(
          quote.costs.activities_eur,
        );
        document.getElementById("cost-total").textContent = ORYVANEO.eur(quote.costs.total_eur);
        document.getElementById("cost-saved").textContent =
          "≈ " + String(quote.optimization.walk_km_saved_vs_naive).replace(".", ",") + " km";
        document.getElementById("cost-transport-label").textContent =
          quote.transport.label +
          " · CP " +
          quote.transport.origin_postal +
          " → " +
          quote.transport.destination_postal +
          " · aller " +
          ORYVANEO.formatSchedule(quote.schedule.depart_at) +
          " · retour " +
          ORYVANEO.formatSchedule(quote.schedule.return_at);

        const days = quote.day_plans;
        const toolbar =
          '<div class="results-toolbar"><span class="count">' +
          days.length +
          " jour" +
          (days.length > 1 ? "s" : "") +
          " · " +
          days.reduce(function (n, d) {
            return n + d.activities.length;
          }, 0) +
          " activités · marche ~" +
          String(quote.optimization.walk_km_total).replace(".", ",") +
          ' km</span><span class="sort">Clustering + trajet</span></div>';

        root.innerHTML =
          toolbar +
          days
            .map(function (d) {
              const href =
                "/detail?city=" +
                q.city +
                "&day=" +
                d.day +
                "&interest=" +
                q.interest +
                "&from=" +
                q.from +
                "&depart_at=" +
                encodeURIComponent(q.depart_at || quote.schedule.depart_at) +
                "&return_at=" +
                encodeURIComponent(q.return_at || quote.schedule.return_at);
              const names = d.activities
                .map(function (a, i) {
                  return i + 1 + ". " + a.name;
                })
                .join(" · ");
              return (
                '<a class="result-row" href="' +
                href +
                '">' +
                '<span class="result-index">J' +
                d.day +
                "</span>" +
                '<div class="result-meta"><h3>' +
                d.title +
                "</h3><p>" +
                names +
                "</p></div>" +
                '<div class="result-price"><div class="total">' +
                ORYVANEO.eur(d.activities_total_eur) +
                '</div><div class="rest">activités · ~' +
                String(d.walk_km).replace(".", ",") +
                " km</div></div></a>"
              );
            })
            .join("");
      } catch (e) {
        root.innerHTML =
          '<p class="error-msg">Impossible de charger le devis. <a href="/">Réessayer</a>.</p>';
      }
    })();
