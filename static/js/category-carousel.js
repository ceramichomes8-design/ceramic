// Infinite Auto-scrolling Category Carousel
document.addEventListener("DOMContentLoaded", () => {
    const carousel = document.getElementById('category-carousel');
    const wrapper = document.getElementById('carousel-wrapper');

    if (!carousel || !wrapper) return;

    const items = Array.from(carousel.children);
    items.forEach(item => carousel.appendChild(item.cloneNode(true)));

    let scrollPosition = 0;
    let animationId = null;
    let paused = false;
    const speed = 0.5;

    function autoScroll() {
        if (!paused) {
            scrollPosition += speed;

            if (scrollPosition >= carousel.scrollWidth / 2) {
                scrollPosition = 0;
            }

            carousel.style.transform = `translateX(-${scrollPosition}px)`;
        }
        animationId = requestAnimationFrame(autoScroll);
    }

    const observer = new IntersectionObserver(entries => {
        entries.forEach(entry => {
            if (entry.isIntersecting && !animationId) autoScroll();
            if (!entry.isIntersecting && animationId) {
                cancelAnimationFrame(animationId);
                animationId = null;
            }
        });
    });

    observer.observe(wrapper);

    wrapper.addEventListener("mouseenter", () => paused = true);
    wrapper.addEventListener("mouseleave", () => paused = false);
});
