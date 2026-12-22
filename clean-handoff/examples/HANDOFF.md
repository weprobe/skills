# Handoff: shop coupon and emailed receipt (23 Dec, 02:40)
Goal: WELCOME10 takes 10% off, and customers get the receipt by email.
Next step: in shop/cart.py change the coupon from "minus 10" to "10% off", then run `python test_cart.py`.

## State now
- shop/cart.py takes off a flat 10. The coupon test fails.
- shop/receipt.py makes the receipt text. Not committed.
- shop/mailer.py does not exist. The chat says it was finished. That is wrong.

## Checked
| What | How | Result |
|---|---|---|
| Tests | `python test_cart.py` | Fails: test_coupon_is_ten_percent |
| Mailer file | `ls shop/mailer.py` | No such file |

## Not checked
- Whether a PostPony account exists. The owner knows.

## Decisions
- PostPony sends the email (owner, in the chat). Why: MailRiver needs a yearly contract.

## Left to do
1. Fix the coupon.
2. Write shop/mailer.py for PostPony. Read the key from an environment variable.
3. Send one real test receipt.

## Waiting for a person
- Owner, after asking Dana: does the coupon also work on sale items?

## Do not redo
- MailRiver. Dropped by the owner because of the yearly contract.
