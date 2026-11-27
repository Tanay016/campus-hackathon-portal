$(document).ready(function () {
    function loadEvents() {
        const q = $('#event-search').val();
        const category = $('#category-filter').val();

        $.get('/api/search/', { q: q, category: category }, function (res) {
            const grid = $('#event-grid');
            grid.empty();

            if (!res.events.length) {
                grid.html('<p class="text-secondary">No matching events found.</p>');
                return;
            }

            res.events.forEach(ev => {
                grid.append(`
                    <article class="col-md-6 col-lg-4">
                        <div class="event-card bg-dark border border-secondary rounded h-100 p-4 d-flex flex-column">
                            <div class="d-flex justify-content-between align-items-center">
                                <span class="badge bg-warning text-dark">${ev.category}</span>
                                <small class="text-secondary">Max Team: ${ev.max_team_size}</small>
                            </div>
                            <h2 class="h4 mt-3">${ev.title}</h2>
                            <p class="text-secondary small">${ev.description}</p>
                            <dl class="small mt-auto">
                                <dt class="text-secondary">Venue</dt><dd>${ev.venue}</dd>
                                <dt class="text-secondary">Starts</dt><dd>${ev.event_date}</dd>
                            </dl>
                            <button class="btn btn-warning fw-bold register-button w-100"
                                    data-event-id="${ev.id}" data-event-title="${ev.title}">Register</button>
                            <button class="btn btn-outline-light w-100 mt-2 leaderboard-button"
                                    data-event-id="${ev.id}">Leaderboard</button>
                        </div>
                    </article>
                `);
            });
        });
    }

    $('#event-search').on('keyup', loadEvents);
    $('#category-filter').on('change', loadEvents);

    $(document).on('click', '.register-button', function () {
        if (!window.IS_AUTHENTICATED) {
            window.location.href = window.LOGIN_URL;
            return;
        }
        $('#register-event-id').val($(this).data('event-id'));
        $('#registerModalTitle').text('Register · ' + $(this).data('event-title'));
        new bootstrap.Modal(document.getElementById('registerModal')).show();
    });

    $('#register-form').on('submit', function (e) {
        e.preventDefault();
        const eventId = $('#register-event-id').val();
        const teamName = $('#team-name').val().trim();

        $.ajax({
            url: `/api/register/${eventId}/`,
            type: 'POST',
            headers: { 'X-CSRFToken': window.CSRF_TOKEN },
            data: { team_name: teamName },
            success: function (res) {
                bootstrap.Modal.getInstance(document.getElementById('registerModal')).hide();
                $('#team-name').val('');
                $('#alert-area').html(`<div class="alert alert-success alert-dismissible fade show">${res.message}<button type="button" class="btn-close" data-bs-dismiss="alert"></button></div>`);
            },
            error: function (xhr) {
                bootstrap.Modal.getInstance(document.getElementById('registerModal')).hide();
                const msg = xhr.responseJSON ? xhr.responseJSON.message : 'Registration failed.';
                $('#alert-area').html(`<div class="alert alert-danger alert-dismissible fade show">${msg}<button type="button" class="btn-close" data-bs-dismiss="alert"></button></div>`);
            }
        });
    });

    $(document).on('click', '.leaderboard-button', function () {
        const eventId = $(this).data('event-id');
        $.get(`/api/leaderboard/${eventId}/`, function (res) {
            $('#leaderboardModalTitle').text(res.event + ' · Leaderboard');
            const list = $('#leaderboard-list');
            list.empty();

            if (!res.leaderboard.length) {
                list.append('<li class="list-unstyled text-secondary">No teams registered yet.</li>');
            } else {
                res.leaderboard.forEach(item => {
                    list.append(`<li class="mb-2"><strong>${item.team_name}</strong> <code>[${item.invite_code}]</code> — <span class="text-warning fw-bold">${item.score} pts</span></li>`);
                });
            }
            new bootstrap.Modal(document.getElementById('leaderboardModal')).show();
        });
    });
});