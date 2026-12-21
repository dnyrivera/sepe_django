const books = document.querySelectorAll(".book");
const list = document.querySelector("#book-list");
const filterInput = document.querySelector("#filter");
const hideButton = document.querySelector("#hide-sold-out");

const notice = document.createElement("p");

function updateNotice() {
	const total = document.querySelectorAll(".book").length;
	notice.textContent = "There are " + total + " books in the catalog.";
}

updateNotice();
list.before(notice);

hideButton.addEventListener("click", function () {
	books.forEach(function (book) {
		if (book.dataset.available === "false") {
			book.remove();
		}
	});
	updateNotice();
});

filterInput.addEventListener("input", function () {
	const text = filterInput.value.toLowerCase();
	let visible = 0;
	document.querySelectorAll(".book").forEach(function (book) {
		const title = book.dataset.title.toLowerCase();
		if (title.includes(text)) {
			book.style.display = "";
			visible += 1;
		} else {
			book.style.display = "none";
		}
	});

	const emptyMsg = document.querySelector("#no-results");
	if (visible === 0 && emptyMsg === null) {
		const newElement = document.createElement("p");
		newElement.id = "no-results";
		newElement.textContent = "No books match that title.";
		list.after(newElement);
	}
	if (visible > 0 && emptyMsg !== null) {
		emptyMsg.remove();
	}
});
