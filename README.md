# Library Manager

## Reflection

### 1. Why is `LibraryItem` abstract, and what happens if `DVD` forgets to write `late_fee()`?
`LibraryItem` is abstract because it defines the shared blueprint for all borrowable items while leaving `late_fee()` to each specific item type, since there is no single default late fee. If `DVD` omits `late_fee()`, Python refuses to instantiate it and raises a `TypeError` stating that `DVD` cannot be instantiated without implementing the abstract method `late_fee`.

### 2. What happens when you read `item.__available` from outside the class, and why do we use `is_available()` instead?
Reading `item.__available` from outside the class raises an `AttributeError` because Python applies name mangling to double-underscore attributes (internally renaming it to `_LibraryItem__available`). Using `is_available()` provides controlled read-only access so outside code can check availability without accidentally modifying the item's internal state directly.

### 3. What is the difference between `LibraryItem.total_items` and `self.title`?
`LibraryItem.total_items` is a class attribute shared across all instances of `LibraryItem` and its subclasses, so there is only one counter tracking the total number of items created. In contrast, `self.title` is an instance attribute that belongs individually to each object, allowing every book, magazine, or DVD to store its own title.