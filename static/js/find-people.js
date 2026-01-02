const clearPeopleSearchResults = () => {
    $("#people-results").html("");
}


const getActionButtonContent = (user) => {
    if (user.is_already_connected) {
        return `
        <button class="btn btn-disabled">
            Connected
        </button>
        `;
    } else if (user.is_connection_request_by_current_user) {
        return `
        <button class="btn btn-disabled">
            Requested
        </button>
        `;
    } else if (user.is_connection_request_by_other_user) {
        return `
        <button class="btn btn-outline-success">
            Accept
        </button>
        `;
    } else {
        return `
        <button class="btn btn-outline-primary">
            Request Connection
        </button>
        `;
    }
}

const getPeopleRow = (user) => {
    return `
    <div class="row mt-1 connection-user-row" data-user-email="${user.email}">
        <div class="col">
            ${user.name}
        </div>
        <div class="col">
            ${user.email}
        </div>
        <div class="col">
            ${getActionButtonContent(user)}
        </div>
    </div>
    `;
}

const findPeople = (searchTerm) => {
    clearPeopleSearchResults();
    const data = { "searchTerm": searchTerm };
    $.ajax({
        url: findPeopleUrl,
        type: 'POST',
        data: JSON.stringify(data),
        success: (data) => {
            const users = data;
            users.forEach((user) => {
                const peopleRowContent = getPeopleRow(user);
                $("#people-results").append(peopleRowContent);
            });
        },
        error: (e) => {
            alert(e.responseJSON.message);
        },
        cache: false,
    });
}

$("#find-people-form").on("submit", (e) => {
    e.preventDefault();

    const searchTerm = $("#people-search-identifier").val();

    findPeople(searchTerm);
})