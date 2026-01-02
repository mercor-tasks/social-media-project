const signup = () => {
    const data = {
        "name": $("#signupForm #name").val(),
        "email": $("#signupForm #email").val(),
        "password": $("#signupForm #password").val(),
    }
    $.ajax({
        url: signupUrl,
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

$("#create_acct_btn").on('click', signup);
