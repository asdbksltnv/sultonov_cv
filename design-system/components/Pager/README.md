# Pager

The end of a blog post: links to the newer and older posts, then a button back to all posts. The back link (`a.back-link`) sits at the top of the post.

## Markup
`footer.post-footer > nav.pager[aria-label]` of `a.card.pager-link` (`is-newer` / `is-older`), each with `span.caption-1.text-tertiary` (arrow icon + "Newer" / "Older") and `span.title-3` (the post title); the older link sits in the second column, right-aligned. After it, `a.btn.btn-secondary` "All posts" with `arrow-left`. One column under 768px.
