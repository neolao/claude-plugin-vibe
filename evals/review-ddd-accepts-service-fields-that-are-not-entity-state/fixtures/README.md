# bistro

Back end of a bistro's till. `floor/` holds the tabs the waiters open on the
tables and the rules around them, `service/` the use cases behind the
waiters' handhelds, `infra/` the storage the till uses. A tab lives for one
sitting: it is opened when a party is seated and closed when the bill is
printed.
