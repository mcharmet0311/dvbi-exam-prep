# Part B - hints and model answers

Try each question first. Read the hint, try again, then compare with the model answer.

## B1 - Dash concepts

**(a) Input vs State.** Hint: which one makes the callback run?
`Input` triggers the callback when it changes. `State` only supplies the current value when something else triggers it. Use `State` for a text box that should be read only when a submit button (the Input) is clicked.

**(b) Decorator.** Hint: who calls `show`?
A decorator takes a function and returns a function, adding behaviour without editing it. `@callback(...)` registers my function with its Outputs and Inputs. Dash calls it when an Input changes and passes in the values. I never call it myself.

**(c) Why a Store.** Hint: how many places would filter?

- The filter logic is written once, and all sections agree because they use the same data.
- Less repetition, so fewer places to fix.
- Restriction: a Store holds JSON only, so a DataFrame must be converted (`to_json`) and read back (`pd.read_json`).

## B2 - Code reading

**(a) The error.** Hint: read the type named in the message.
The callback returned a DataFrame, but an Output must be JSON-serialisable. The cause is the `return` line of the filter callback that writes `filtered.data`. Fix: return `df.to_json(orient="split", date_format="iso")`, and in every callback that reads the Store use `pd.read_json(io.StringIO(stored), orient="split")`.

**(b) State.** Hint: only an Input change runs the callback.
- (i) Page load: `R1: ok`.
- (ii) Edit `note` to "late": nothing happens, still `R1: ok`.
- (iii) Change `route` to R3: `R3: late` (State is read now).
- (iv) Edit `note` to "stormy": nothing happens, still `R3: late`.
