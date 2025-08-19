if(data.message.includes("added")){
    heart.style.color = "red";
} else {
    heart.style.color = "grey";
}

document.addEventListener('DOMContentLoaded', () => {
    const hearts = document.querySelectorAll('.wishlist-heart');

    hearts.forEach(heart => {
        heart.addEventListener('click', () => {
            const productId = heart.getAttribute('data-id');
            const action = heart.classList.contains('added') ? 'remove' : 'add';
            const url = `/wishlist/${action}/${productId}/`;

            fetch(url, {
                method: 'POST',
                headers: {
                    'X-CSRFToken': getCookie('csrftoken'),
                    'Accept': 'application/json',
                },
                credentials: 'same-origin'
            })
            .then(response => response.json())
            .then(data => {
                if (action === 'add') {
                    heart.classList.add('added');
                    heart.style.color = 'red';
                } else {
                    heart.classList.remove('added');
                    heart.style.color = 'grey';
                }
            })
            .catch(error => console.error('Error:', error));
        });
    });
});

// CSRF token helper
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

document.addEventListener('DOMContentLoaded', () => {
    const hearts = document.querySelectorAll('.wishlist-heart');

    hearts.forEach(heart => {
        heart.addEventListener('click', () => {
            const productId = heart.getAttribute('data-id');
            const url = `/wishlist/toggle/${productId}/`;

            fetch(url, {
                method: 'POST',
                headers: {
                    'X-CSRFToken': getCookie('csrftoken'),
                    'Accept': 'application/json',
                },
                credentials: 'same-origin'
            })
            .then(response => response.json())
            .then(data => {
                if (data.message.includes("added")) {
                    heart.classList.add('added');
                    heart.style.color = 'red';
                } else {
                    heart.classList.remove('added');
                    heart.style.color = 'grey';
                }
            })
            .catch(error => console.error('Error:', error));
        });
    });
});

function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

