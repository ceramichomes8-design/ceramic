// Counter Number Animation
document.addEventListener("DOMContentLoaded", () => {
    const options = { threshold: 0.5 };

    const counterObserver = new IntersectionObserver(entries => {
        entries.forEach(entry => {
            if (!entry.isIntersecting) return;

            const counter = entry.target;
            const target = parseInt(counter.dataset.count);
            const duration = 2000;
            const step = target / (duration / 16);
            let current = 0;

            const animate = () => {
                current += step;
                if (current < target) {
                    counter.textContent = Math.floor(current) + '+';
                    requestAnimationFrame(animate);
                } else {
                    counter.textContent = target + '+';
                }
            };

            animate();
            counterObserver.unobserve(counter);
        });
    }, options);

    document.querySelectorAll('.count').forEach(counter => {
        counterObserver.observe(counter);
    });
});

