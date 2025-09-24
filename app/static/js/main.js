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

function sortJokes() {
    const sortSelect = document.getElementById('sortSelect');
    const jokesContainer = document.getElementById('jokesContainer');
    const jokes = Array.from(jokesContainer.querySelectorAll('.joke'));
    const sortValue = sortSelect.value;

    jokes.sort((a, b) => {
        switch(sortValue) {
            case 'most-liked':
                const aLikes = parseInt(a.querySelector('.like-counter').textContent);
                const bLikes = parseInt(b.querySelector('.like-counter').textContent);
                return bLikes - aLikes;
            case 'least-liked':
                const aLikesLeast = parseInt(a.querySelector('.like-counter').textContent);
                const bLikesLeast = parseInt(b.querySelector('.like-counter').textContent);
                return aLikesLeast - bLikesLeast;
            case 'newest':
                const aDate = new Date(a.querySelector('.created-at').textContent);
                const bDate = new Date(b.querySelector('.created-at').textContent);
                return bDate - aDate;
            case 'oldest':
                const aDateOld = new Date(a.querySelector('.created-at').textContent);
                const bDateOld = new Date(b.querySelector('.created-at').textContent);
                return aDateOld - bDateOld;
            default:
                return 0;
        }
    });

    const sortContainer = jokesContainer.querySelector('.sort-container');
    jokesContainer.innerHTML = '';
    jokesContainer.appendChild(sortContainer);
    
    jokes.forEach(joke => jokesContainer.appendChild(joke));
}