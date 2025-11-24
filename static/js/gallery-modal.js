// Function to open the modal
export function openModal(imageUrl) {
    const modal = document.getElementById('imageModal');
    const modalImage = document.getElementById('modalImage');

    if (!modal || !modalImage) return;

    modalImage.src = imageUrl;
    modal.classList.remove('hidden');
    modal.classList.add('flex');
}

// Function to close the modal
export function closeModal() {
    const modal = document.getElementById('imageModal');
    const modalImage = document.getElementById('modalImage');

    if (!modal || !modalImage) return;

    modal.classList.add('hidden');
    modal.classList.remove('flex');
    modalImage.src = "";
}

// Close modal when clicking outside the image
document.addEventListener("DOMContentLoaded", () => {
    const modal = document.getElementById('imageModal');

    if (!modal) return;

    modal.addEventListener('click', (e) => {
        if (e.target.id === 'imageModal') {
            closeModal();
        }
    });

    // Initialize Lucide icons if available
    if (typeof lucide !== 'undefined') {
        lucide.createIcons();
    }
});
