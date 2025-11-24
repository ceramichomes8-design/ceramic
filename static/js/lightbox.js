// Image Lightbox with navigation
let lbIndex = 0;
let lbItems = [];

document.addEventListener("DOMContentLoaded", () => {
    const triggers = document.querySelectorAll(".lightbox-trigger");

    const lightbox = document.getElementById("lightbox");
    const lightboxImg = document.getElementById("lightboxImage");
    const lightboxTitle = document.getElementById("lightboxTitle");

    const closeBtn = document.getElementById("closeLightbox");
    const prevBtn = document.getElementById("prevLightbox");
    const nextBtn = document.getElementById("nextLightbox");

    if (!lightbox || !triggers.length) return;

    // Collect items
    lbItems = Array.from(triggers).map(t => ({
        src: t.dataset.image,
        title: t.dataset.title || ""
    }));

    function update() {
        const item = lbItems[lbIndex];
        lightboxImg.src = item.src;
        lightboxTitle.textContent = item.title;
    }

    function open(index) {
        lbIndex = index;
        update();
        lightbox.classList.remove("hidden");
        document.body.style.overflow = "hidden";
    }

    function close() {
        lightbox.classList.add("hidden");
        document.body.style.overflow = "";
    }

    function next() {
        lbIndex = (lbIndex + 1) % lbItems.length;
        update();
    }

    function prev() {
        lbIndex = (lbIndex - 1 + lbItems.length) % lbItems.length;
        update();
    }

    triggers.forEach((t, i) =>
        t.addEventListener("click", () => open(i))
    );

    closeBtn.addEventListener("click", close);
    nextBtn.addEventListener("click", next);
    prevBtn.addEventListener("click", prev);

    // Close on background click
    lightbox.addEventListener("click", e => {
        if (e.target === lightbox) close();
    });

    // Keyboard navigation
    document.addEventListener("keydown", e => {
        if (lightbox.classList.contains("hidden")) return;

        if (e.key === "Escape") close();
        if (e.key === "ArrowRight") next();
        if (e.key === "ArrowLeft") prev();
    });
});

