function openJokeTypeSelector() {
    document.getElementById('jokeTypeSelector').classList.add('show');
    document.body.style.overflow = 'hidden';
}

function closeJokeTypeSelector() {
    document.getElementById('jokeTypeSelector').classList.remove('show');
    document.body.style.overflow = 'auto';
}

function openAddJokeContainer() {
    closeJokeTypeSelector();
    document.getElementById('addJokeContainer').classList.add('show');
    document.body.style.overflow = 'hidden';
}

function closeAddJokeContainer() {
    document.getElementById('addJokeContainer').classList.remove('show');
    document.getElementById('jokeTypeSelector').classList.add('show');
    document.body.style.overflow = 'hidden';
}

function openAddImageJokeContainer() {
    closeJokeTypeSelector();
    document.getElementById('addImageJokeContainer').classList.add('show');
    document.body.style.overflow = 'hidden';
}

function closeAddImageJokeContainer() {
    document.getElementById('addImageJokeContainer').classList.remove('show');
    document.getElementById('jokeTypeSelector').classList.add('show');
    document.body.style.overflow = 'hidden';
}


let currentEditingJoke = null;

function edit_joke(jokeId) {
    const joke = document.getElementById(`joke-${jokeId}`);
    const title = joke.querySelector('.joke-title').textContent;
    const text = joke.querySelector('.joke-text').textContent;
    
    document.getElementById('editJokeTitle').value = title;
    document.getElementById('editJokeText').value = text;
    
    const form = document.getElementById('editJokeForm');
    form.action = `/jokes/${jokeId}/edit`;
    
    currentEditingJoke = {
        id: jokeId,
        element: joke
    };
    
    const container = document.getElementById('editJokeContainer');
    container.classList.add('show');
    document.body.style.overflow = 'hidden';
}

function closeEditJokeContainer() {
    const container = document.getElementById('editJokeContainer');
    container.classList.remove('show');
    document.body.style.overflow = 'auto';
    currentEditingJoke = null;
}

window.addEventListener('click', function(event) {
    const addJokeContainer = document.getElementById('addJokeContainer');
    const editContainer = document.getElementById('editJokeContainer');
    const addJokeTypeSelector = document.getElementById('jokeTypeSelector');
    const addImageJokeContainer = document.getElementById('addImageJokeContainer');

    
    if (event.target === addJokeContainer) {
        closeAddJokeContainer();
    }

    if (event.target === editContainer) {
        closeEditJokeContainer();
    }

    if (event.target === addJokeTypeSelector) {
        closeJokeTypeSelector();
    }

    if (event.target === addImageJokeContainer) {
        closeAddImageJokeContainer();
    }
});

document.addEventListener('keydown', function(event) {
    if (event.key === 'Escape') {
        closeAddJokeContainer();
        closeEditJokeContainer();
        closeJokeTypeSelector();
        closeAddImageJokeContainer();
    }
});

function delete_joke(jokeId) {
    fetch(`/jokes/${jokeId}/delete`, {
        method: "POST"
    }).then(() => {
        const jokeElement = document.getElementById(`joke-${jokeId}`);
        if (jokeElement) {
            jokeElement.remove();
        }
    });
}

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

    jokes.forEach(joke => jokesContainer.appendChild(joke));
}

function vote(jokeId, type) {
    fetch(`/jokes/${jokeId}/${type}`, {
        method: "POST"
    }).then(() => {
        const scoreElement = document.getElementById(`score-${jokeId}`);
        let currentScore = parseInt(scoreElement.textContent);
        if (type === 'upvote') {
            currentScore += 1;
        } else if (type === 'downvote') {
            currentScore -= 1;
        }
        scoreElement.textContent = currentScore;
    });
}

function vote_comment(commentId, type) {
    fetch(`/comments/${commentId}/${type}`, {
        method: "POST"
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById(`comment-score-${commentId}`).innerText = data.score;
    });
}

// Theme toggle functionality
let isDarkTheme = false;

function toggleTheme() {
    isDarkTheme = !isDarkTheme;
    document.documentElement.setAttribute('data-theme', isDarkTheme ? 'dark' : 'light');
    
    // Store theme preference
    localStorage.setItem('theme', isDarkTheme ? 'dark' : 'light');
}

// Load saved theme on page load
document.addEventListener('DOMContentLoaded', function() {
    const savedTheme = localStorage.getItem('theme');
    if (savedTheme) {
        isDarkTheme = savedTheme === 'dark';
        document.documentElement.setAttribute('data-theme', savedTheme);
    }
});

function randomJoke() {
    ids = Array.from(document.querySelectorAll('.joke')).map(joke => joke.id.split('-')[1]);
    const randomId = ids[Math.floor(Math.random() * ids.length)];
    location.href = `/jokes/${randomId}`;
}