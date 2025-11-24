// Testimonials carousel (optimized)
document.addEventListener("DOMContentLoaded", () => {
    const carousel = document.getElementById('carousel');
    const prevBtn = document.getElementById('prevBtn');
    const nextBtn = document.getElementById('nextBtn');
    const dots = document.querySelectorAll('.dot');

    if (!carousel || !prevBtn || !nextBtn) return;

    let current = 0;
    const total = 6;
    const perView = window.innerWidth >= 768 ? 3 : 1;
    const maxIndex = Math.ceil(total / perView) - 1;

    function update() {
        const offset = current * (100 / perView);
        carousel.style.transform = `translateX(-${offset}%)`;

        dots.forEach((dot, i) => {
            dot.classList.toggle("bg-gray-800", i === current);
            dot.classList.toggle("bg-gray-300", i !== current);
        });
    }

    nextBtn.addEventListener("click", () => {
        current = (current + 1) % (maxIndex + 1);
        update();
    });

    prevBtn.addEventListener("click", () => {
        current = current === 0 ? maxIndex : current - 1;
        update();
    });

    dots.forEach((dot, index) =>
        dot.addEventListener("click", () => {
            current = index;
            update();
        })
    );
});
