# License Decision

This is a practical project decision note, not legal advice.

Final selected license: MIT License.

Top-level `LICENSE` file status: added.

## Recommendation

Recommended final license: MIT.

Why MIT fits this project:

- The project is educational and designed to be easy for other students or clubs to understand, reuse, and adapt.
- MIT is widely recognized by recruiters, students, and open-source readers.
- It keeps the public package simple and low-friction.
- It works well for a portfolio project where the main goal is to show design, documentation, and technical implementation.

## MIT License

Pros:

- Simple and permissive.
- Easy for other clubs or students to reuse.
- Common for educational/demo repositories.
- Minimal legal complexity for a portfolio project.
- Recruiter-friendly because it is familiar.

Cons:

- Does not require derivative projects to stay open source.
- Provides limited explicit patent language compared with Apache-2.0.
- Does not prevent commercial reuse.

Best fit if:

- The goal is a public educational portfolio repo.
- Reuse by other students/clubs is acceptable.
- Simplicity matters more than strict downstream control.

## Apache-2.0

Pros:

- Permissive like MIT.
- Includes more explicit patent language.
- Better if the code could become a formal open-source package later.

Cons:

- Longer and more formal.
- Slightly heavier than needed for a simple educational portfolio project.

Best fit if:

- The project may grow into a more formal reusable software package.
- Explicit patent terms matter.

## GPL

Pros:

- Keeps derivative works open under the same license family.
- Good if preserving openness is more important than broad reuse flexibility.

Cons:

- Less flexible for users.
- Can discourage reuse in mixed-license projects.
- Usually heavier than needed for a finance club educational simulation.

Best fit if:

- The goal is to require future versions to remain open source.

## Private / No License

Pros:

- Keeps reuse rights restricted by default.
- Good if the project should remain portfolio-visible but not reusable.

Cons:

- Ambiguous for students or other clubs who might want to adapt it.
- Less friendly for public GitHub presentation.
- Recruiters may read it as unfinished from a publishing standpoint.

Best fit if:

- Josh wants to show the project but not permit reuse.

## Files Updated

MIT has been applied to:

- `LICENSE` at the repo root.
- A short license line in `README.md`.

Optional later update:

- License note in `docs/safety-disclaimer.md` if desired.

Also decide whether the license applies only to:

- landing-repo documentation, or
- landing-repo documentation plus copied example code/assets, or
- all linked repos after they are published.

## Important Reminder

The software license is separate from the educational disclaimer.

The public repo should still say:

- educational simulation only
- not investment advice
- no real money
- no live trading
- no real performance claims
