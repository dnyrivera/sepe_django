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
