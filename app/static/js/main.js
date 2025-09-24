function openAddJokeContainer() {
    const container = document.getElementById('addJokeContainer');
    container.classList.add('show');
    document.body.style.overflow = 'hidden';
}

function closeAddJokeContainer() {
    const container = document.getElementById('addJokeContainer');
    container.classList.remove('show');
    document.body.style.overflow = 'auto';
}

window.addEventListener('click', function(event) {
    const container = document.getElementById('addJokeContainer');
    if (event.target === container) {
        closeAddJokeContainer();
    }
});

document.addEventListener('keydown', function(event) {
    if (event.key === 'Escape') {
        closeAddJokeContainer();
    }
});