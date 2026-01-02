const login = () => {
    const data = {
        "email": $("#loginForm #email").val(),
        "password": $("#loginForm #password").val(),
    }
    $.ajax({
        url: loginUrl,
        type: 'POST',
        data: JSON.stringify(data),
        success: (data) => {
            window.location.href = homeUrl;
        },
        error: (e) => {
            alert(e.responseJSON.message);
        },
        cache: false,
    });
}

$("#login_btn").on('click', login);
