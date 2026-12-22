# Inline code and code blocks

<!-- margin: term | Code block | Lines between two fences of three backticks, shown exactly as typed. -->

<!-- handbook: 8, 9, 41, 42 -->

````markdown
The file is `notes.md`.

```python
print("hello")
```
````

**You should see** the text exactly as typed, and the block in a fixed-width box.

**If the rest of the page turns into code:** add the closing three backticks on their own line. To show three backticks, wrap them in a fence of four.

**Fix it here.** The last sentence is stuck inside the code. Close the block.

<!-- try: pre + p | The sentence is ordinary text again. -->
````text
```python
print("hello")

This sentence is not code.
````

**Keep in mind:** a code block displays code. It does not run it.
