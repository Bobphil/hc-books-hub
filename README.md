# HC Books Hub

A single front door to Robert Mertzman's Pressbooks titles and their companion tools.

- **Content lives in Pressbooks.** This hub only links to it; nothing here writes to any book.
- **One list drives the page:** `data/books.json`. Add a book or mark a chapter installed there; `index.html` renders it.
- **Kept separate** from `rmertzman-tech/what-may-we-carry-forward-super`, which remains the *What May We Carry Forward?* companion app. The hub links to it.
- **Check before merging:** `python tests/check_books.py` (also runs on every pull request).

Chapter states in `books.json`: `installed` (live, linked), `ready` (code prepared), `held` (drafted, waiting for its stage), `planned`.

Licence: CC BY-NC-SA 4.0, © 2027 Philosophy Lab Corporation.
