// Finn karusellen i HTML-en.
const container = document.querySelector(".planet-container");

// Finn listen med planetkort og knappene inne i karusellen.
const track = container.querySelector(".planet-list");
const previousButton = container.querySelector(".carousel-button--previous");
const nextButton = container.querySelector(".carousel-button--next");

// Hent alle planetkortene. Rekkefølgen kommer fra HTML-en.
const cards = track.querySelectorAll(".planet-card");

// Start med første planet. Hvis HTML-en har en aktiv planet, bruk den i stedet.
let activeIndex = 0;

for (let cardIndex = 0; cardIndex < cards.length; cardIndex++) {
    const card = cards[cardIndex];

    if (card.classList.contains("active-planet")) {
        activeIndex = cardIndex;
        break;
    }
}

// Hindrer musehjulet i å bytte flere planeter på én gang.
let wheelLocked = false;

// Viser planeten på den valgte plassen og oppdaterer sideplanetene.
function showPlanet(index) {
    // Gå til siste planet hvis vi går bakover fra den første.
    if (index < 0) {
        index = cards.length - 1;
    }

    // Gå til første planet hvis vi går framover fra den siste.
    if (index >= cards.length) {
        index = 0;
    }

    activeIndex = index;

    // Finn nummeret til planeten som skal vises på hver side.
    let previousIndex = activeIndex - 1;
    if (previousIndex < 0) {
        previousIndex = cards.length - 1;
    }

    let nextIndex = activeIndex + 1;
    if (nextIndex >= cards.length) {
        nextIndex = 0;
    }

    // Gå gjennom hvert kort og gi det riktige CSS-klasser.
    for (let cardIndex = 0; cardIndex < cards.length; cardIndex++) {
        const card = cards[cardIndex];

        if (cardIndex === activeIndex) {
            card.classList.add("active-planet");
        } else {
            card.classList.remove("active-planet");
        }

        if (cardIndex === previousIndex) {
            card.classList.add("side-planet");
        } else if (cardIndex === nextIndex) {
            card.classList.add("side-planet");
        } else {
            card.classList.remove("side-planet");
        }

        if (cardIndex === previousIndex) {
            card.classList.add("previous");
        } else {
            card.classList.remove("previous");
        }

        if (cardIndex === nextIndex) {
            card.classList.add("next");
        } else {
            card.classList.remove("next");
        }
    }
}

// Vis startplanet og de to planetene ved siden av den.
showPlanet(activeIndex);

// Forrige-knappen viser planeten før den aktive.
previousButton.addEventListener("click", function () {
    showPlanet(activeIndex - 1);
});

// Neste-knappen viser planeten etter den aktive.
nextButton.addEventListener("click", function () {
    showPlanet(activeIndex + 1);
});

// Musehjulet bytter planet når det brukes over karusellen.
container.addEventListener(
    "wheel",
    function (event) {
        // deltaY er loddrett rulling. deltaX er vannrett rulling.
        const verticalMovement = Math.abs(event.deltaY);
        const horizontalMovement = Math.abs(event.deltaX);

        // Ignorer vannrett rulling fra for eksempel en styreflate.
        if (verticalMovement <= horizontalMovement) {
            return;
        }

        // Stopp nettleseren fra å rulle hele siden.
        event.preventDefault();

        if (wheelLocked === true) {
            return;
        }

        wheelLocked = true;

        // Rulling ned betyr neste planet; rulling opp betyr forrige.
        let direction = 0;

        if (event.deltaY > 0) {
            direction = 1;
        } else {
            direction = -1;
        }

        showPlanet(activeIndex + direction);

        // Lås musehjulet i et halvt sekund, så ett rull ikke hopper langt.
        window.setTimeout(function () {
            wheelLocked = false;
        }, 500);
    },
    { passive: false }
);
