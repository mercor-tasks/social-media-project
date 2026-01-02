const connectionAction = (toEmailId, action, btnToChange) => {
    const data = {
        "toEmail": toEmailId,
        "action": action,
    };
    console.log(data)
}

$(document).on('click', ".connection-user-row button", (e) => {
    const closestButton = $(e.target).closest('button');
    if ($(closestButton).hasClass('btn-disabled')) {
        return;
    }

    const emailId = $(e.target).closest(".connection-user-row").attr('data-user-email').trim();
    const action = $(closestButton).html().trim();
    connectionAction(emailId, action, closestButton);
})