# Technical Interview Questions: Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Other answers can be as good. Use the rubric to judge what yours has.

## Junior

### Question 1

When is an automated test not worth writing?

I ask what would happen if the code broke, and how often somebody will run it. A test costs time to write, to read and to change. It is worth that when the code stays, changes, or can be wrong without anybody noticing. For example, the rule that a product needs restock at its reorder point deserves a test: one wrong sign would hide a product, and nobody would see it. A script that I run once to rename ten files does not need one, because I look at the ten names afterwards. I would also not test that Python can add two numbers, because that is not our code. If I decide not to write a test, I say how I checked the result, so that the decision is visible.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Names a cost of tests as well as their benefit
- Decides by the consequence of a defect and by who would notice it
- Gives one example that deserves a test and one that does not
- Says how to check the result when there is no test

**Lesson:** [Why Test Software](../../../modules/m00/why-test/README.md)

### Question 2

What makes a test easy to understand when it fails?

When a test fails, I read the name first, then the message, and the code last. So the name should say the situation and the expected result, such as `test_product_at_the_reorder_point_needs_restock`. The name `test_restock_2` would force me to open the file. Inside, I separate three parts with blank lines: prepare the data, do one action, check the result. With one action for each test, a failure points to one rule. In the `assert`, I compare the real value with the expected one, so that pytest shows both. `assert product.quantity == 7` tells me that I got 6, but `assert ok` tells me only that something was false. I also keep in the test the numbers that explain the result, and leave the others out.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Wants a name with the situation and the expected result
- Separates preparation, action and check, with one action
- Explains why the comparison belongs in the `assert`
- Compares a good example with a poor one

**Lesson:** [Arrange, Act, Assert](../../../modules/m01/arrange-act-assert/README.md), [Names That Explain Behavior](../../../modules/m01/test-names/README.md)

### Question 3

How do you choose between an exact, an approximate and an unordered comparison in a test?

I start from what the rule promises. Most of the time the answer is exact, and `==` is right: 10 units minus 3 are 7, not almost 7. For a number with a fraction, a correct calculation may differ in the last digits, because the computer stores an approximation. There I use `pytest.approx`, for example when 10 units at 3 for each day last `pytest.approx(3.3333333)` days. For a collection, I ask whether the order is part of the rule. The list of products comes in SKU order, so I compare lists. If nobody promised an order, I sort both sides before I compare. I avoid a comparison that is looser than the rule. Checking only the length of a list would pass with the wrong products, and nobody would look at it again.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Decides by what the rule promises, not by what makes the test pass
- Explains why numbers with a fraction need a tolerance
- Asks whether the order of a collection is part of the rule
- Warns about a comparison that is too loose, with an example

**Lesson:** [Comparing Numbers and Collections](../../../modules/m01/comparing-values/README.md)

### Question 4

The rule is: "Orders of 20 units or more have free delivery." How do you choose the test cases?

First I split the inputs into groups that must behave alike: orders that pay, orders with free delivery, and amounts that make no sense, such as 0. One case from each group is a start. Then I look at the boundaries, because that is where people write `>` instead of `>=`. So I test 19, which pays, and 20, which does not. With whole numbers, these two neighbors show an error in either direction. At the other boundary I test 1, the smallest order, and 0, which must be refused. The rule does not say what happens with 0, so I ask the person who decides, instead of running the code and copying its answer. I would not add 25, 30 and 40, because they repeat the same group and would find the same defects as 20.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Names the groups, including the amounts that are not valid
- Tests 19 and 20 and says which mistake they find
- Notices that the rule does not cover 0 and asks who decides
- Leaves out repeated cases and says why

**Lesson:** [From a Rule to Test Cases](../../../modules/m02/from-rule-to-cases/README.md), [Equivalence Partitions](../../../modules/m02/equivalence-partitions/README.md), [Boundary Values](../../../modules/m02/boundary-values/README.md)

### Question 5

When do you use a parametrized test, and when do you write separate tests?

I parametrize when the steps are the same and only the values change. For example, amounts of 0 and -1 must both be refused with the same error, so one function with two cases is enough. Each case runs alone and has its own ID, so a failure tells me which value broke. A loop inside one test would stop at the first failure and hide the others. I write separate tests when the steps or the reason are different. Taking units and refusing an order are two rules, and each one deserves a name. A warning sign is an `if` inside the parametrized test, such as "if it should fail, use `pytest.raises`". Then there are two tests in one function, and the reader must work out which path each case takes. I would split it.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Parametrizes when only the values change
- Explains the advantage over a loop: each case runs and reports alone
- Separates tests for different rules
- Recognizes logic inside the test as a warning

**Lesson:** [Parametrized Tests](../../../modules/m02/parametrization/README.md)

### Question 6

What is a property in testing, and what does it add to tests with fixed examples?

A property is something that is true for every valid input, and not only for one example. In an inventory, receiving some units and then removing the same units gives back the same product. I do not need to write the expected quantity for each case, so a loop can try hundreds of starting quantities and amounts, including some that I would not have chosen. That is what a property adds: many inputs at a low cost. It has limits. If `receive` and `remove` both did nothing, this property would still hold, so I also keep a few examples with exact results, such as 10 plus 5 gives 15. When a property fails, the message must show the input, or I cannot repeat the failure. And I do not copy the formula of the code into the test, because both would share the same mistake.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Defines a property as true for every valid input
- Gives a concrete property of a real rule
- Names a defect that the property would not find, or keeps exact examples too
- Says that the failing input must be visible

**Lesson:** [Invariants and Property Thinking](../../../modules/m02/invariants-and-properties/README.md)

### Question 7

When do you prepare test data with a fixture, and when with a plain function?

I use a fixture when several tests need the same starting point, or when something must be cleaned up at the end, such as a database connection. The test asks for it by name, and pytest gives each test a new one. I use a plain function, a data factory, when each test needs a small variation. For example, `make_product(quantity=4, reorder_point=4)` has defaults for the SKU and the name, and shows only the two numbers that explain the result. With a fixed fixture, those numbers would be in another place, and the reader would have to look for them. If the result depends on a value, I write it in the test, even when it is equal to the default. The two work together: a fixture can open the connection, and the factory can create the products of each test.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Uses a fixture for a shared starting point or for cleanup
- Uses a function when each test needs a variation
- Keeps in the test the values that explain the result
- Gives an example of each one

**Lesson:** [Your First Fixture](../../../modules/m03/first-fixture/README.md), [Data Factories](../../../modules/m03/data-factories/README.md)

### Question 8

How do you test a function that writes a file?

I never let the test write to a fixed place, because it could replace a real file and leave data for the next run. With the fixture `tmp_path`, pytest gives each test a new, empty folder. For this to work, the function must accept the path as an argument. If it does not, I would change that first. Then I check what the user needs. For a function `save(stock, path)`, I save a stock, load the file again and compare the products. I use a name with an accent, because the encoding is a common mistake. That test can hide a problem if `save` and `load` have the same mistake, so another test reads the text of the file and looks for that name. I also save twice to the same path, to check that the second file replaces the first.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Uses a new folder for each test and says what a fixed place would cause
- Asks for a path that can be passed in
- Checks the content, and not only that the file exists
- Names a case that is easy to forget, such as accents or a second save

**Lesson:** [Temporary Files with tmp_path](../../../modules/m03/tmp-path/README.md)

## Mid-level

### Question 9

What is dependency injection, and how does it help tests? Does it have a cost?

It means that a function receives what it needs instead of looking for it. In Python this can be a simple parameter. For example, `notify(stock, send, history, today)` receives the function that sends the message and the date. A test passes a function that appends to a list and a fixed date, and needs no mail server and no patch. In the program, a short function reads the settings and passes the real ones. That separates the decision, which has many cases, from the communication, which has few. The cost is a longer list of parameters and one more function to read. So I inject what is slow, changes by itself or has an effect outside, such as mail, clock and network. I would not inject the rule that compares two numbers: a test can use the real one.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Explains it as receiving instead of looking for, without needing a library
- Shows with an example what the test passes in
- Names a cost
- Chooses what to inject by a criterion

**Lesson:** [Dependencies as Parameters](../../../modules/m04/dependencies-as-parameters/README.md)

### Question 10

When do you prefer a fake written by hand to a mock?

I prefer a fake when the test needs memory: what one call stores, another call must find. The rule "one alert a day for each product" is a good example. The test calls `notify` twice on the same day and expects one message, and then once on the next day and expects another. A fake history with a set of pairs, product and day, does this in a few lines, and the test checks results. With a mock, I would have to program each answer, and the test would repeat what I believe about the code. I prefer a mock when the call itself is the contract, for example that the message went out exactly once with this subject, or to cause an error with `side_effect`. The risk of a fake is that it becomes different from the real one, so I run the same contract tests on both.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Chooses a fake when calls depend on each other
- Gives a case in which a mock is the better choice
- Explains how a mock can repeat the implementation
- Names the risk of the fake and a protection against it

**Lesson:** [Hand-Written Fakes](../../../modules/m04/hand-written-fakes/README.md), [Mock Objects and Call Checks](../../../modules/m04/mock-objects/README.md)

### Question 11

Somebody reorganized a module without changing what it does, and 40 tests failed. What does this tell you, and what do you do?

It suggests that the tests know how the code works, and not only what it promises. First I check the claim, because the change may have broken something: I compare some visible results before and after. If they are the same, I read a few failures. Usually they say things like "expected call to `_load`", which is a private step. I would not repair 40 mocks one by one, because the next change would break them again. I would write a few tests around the behavior, such as "after this order, the stock has 7 units", with the real rules and doubles only at the border: mail, network, clock. Then I plant some defects, see that the new tests catch them, and delete the old ones. I would do it in a separate change from the reorganization, so that each one is easy to review.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Checks first that the behavior really did not change
- Identifies tests that are tied to the implementation
- Proposes tests of visible behavior, with doubles only at the border
- Has a way to show that no protection is lost

**Lesson:** [When There Are Too Many Mocks](../../../modules/m04/too-many-mocks/README.md)

### Question 12

Your fast tests use a fake database. How do you know that the fake behaves like the real one?

I do not trust it: I check it with contract tests. A contract is what the rest of the code expects from the storage: which methods exist, what they return and which errors they raise. I write those tests once and run them on both, with a parametrized fixture that creates the fake or the real SQLite storage. For example, adding the same SKU twice must raise `ValueError`, and an unknown SKU must raise `UnknownProduct`. If the fake accepted the repeated SKU, a defect would pass in all the fast tests and appear only for the user. The contract covers only what I wrote in it. So when a defect escapes because of a difference, I add that case to the contract. Things that only the database has, such as saving to a file and constraints, need their own integration tests.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Describes one set of tests that runs on both implementations
- Includes errors in the contract, and not only good results
- Gives a concrete difference and its consequence
- Says what the contract does not cover

**Lesson:** [Contracts Between Layers](../../../modules/m05/contract-between-layers/README.md)

### Question 13

How do you divide the tests of a new feature between unit and integration tests?

I write down what I am afraid of, and each fear shows its level. Suppose a new API route that removes units. The rule has many cases: 0 units, 1, the whole stock, one unit too many. They run in memory as unit tests, fast and with a failure that points to one line. The route itself has another risk: the translation. Does a refusal become 409 and an unknown product 404? One integration test for each answer is enough, without repeating all the amounts. A third risk is that the change is not saved, and there I use a real database file. So I end with many unit tests and a few integration tests, but the number is a result and not a target. If the rule were trivial and the queries difficult, I would have more integration tests than unit tests.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Starts from risks, not from a fixed proportion
- Puts the many cases of the rule at the unit level
- Names a risk that only an integration test can see
- Avoids repeating the same cases at two levels

**Lesson:** [Choosing the Test Level](../../../modules/m05/choosing-the-level/README.md), [Testing a Small API](../../../modules/m05/api-tests/README.md)

### Question 14

What makes an integration test reliable?

It is reliable when only a change in the code can change its result. So I look for everything else that could do it. Shared data comes first: each test gets its own database in a temporary folder, with a few known rows, so the order does not matter. Then the clock: I pass a fixed date, because a test that asks for today twice can fail at midnight. Then the network: I replace the call to another computer with a function that I control. Connections must be closed at the end, also when the test fails, or Windows will not let the file be deleted. If a test is still slow, I mark it, so that I can leave it out while I program, but it runs before each delivery. To check all this, I run the tests in reverse order and one of them alone.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Names at least two sources of variation: data, clock, network
- Says how to control each one
- Closes resources, also after a failure
- Checks the independence by changing the order or running one alone

**Lesson:** [Fast and Reliable Integration Tests](../../../modules/m05/reliable-integration/README.md), [An Isolated SQLite Database](../../../modules/m05/sqlite-isolation/README.md)

### Question 15

A user reports: "Sometimes the stock is wrong after an import." What do you do before you change any code?

I turn the report into steps that fail every time. I ask three things: what went in, with the exact file; what came out, with the number that was wrong; and what should have come out. "Sometimes" means that some input is missing from the report, so I compare a file that worked with one that did not. Perhaps only one of them has a repeated SKU, or came from another program. I also read the log of that day. Then I import the real file into a new database. When it fails, I reduce it: I remove half of the rows and run again, until two or three rows remain and each one is necessary. That small case becomes the regression test. If I cannot reproduce it, I say so and add a log record that would help next time. I do not guess a correction.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Asks for the exact input, the result and the expected result
- Treats "sometimes" as a missing input and looks for the difference
- Reduces the case until each part is necessary
- Says what to do when the defect cannot be reproduced

**Lesson:** [Reproducing a Defect](../../../modules/m06/reproducing-a-defect/README.md), [Reducing the Failing Case](../../../modules/m06/reducing-the-case/README.md)

### Question 16

Should tests check log messages?

Only some of them. Most records are notes for the person who investigates, and a test of their text would fail with each change of wording. I test a record when somebody depends on it, above all when it is the only sign of a problem. In our alert service, `notify` returns an empty list when there is nothing to send, and also when the mail server refuses the message. Only the log shows the difference, and the team watches it. So I test that a failed delivery writes a record of level `ERROR` with the SKU. I use `caplog`, and check the level and the important part, not the complete sentence. I also check that a normal day writes no error, because an alarm that always rings is ignored. If many tests need the log to know what happened, perhaps the function should return more information.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Tests only the records on which somebody depends
- Gives a case in which the log is the only sign
- Checks the level and the important part, not the whole sentence
- Names the cost of testing every message

**Lesson:** [Logs and Captured Output](../../../modules/m06/logs-and-captured-output/README.md)

## Senior

### Question 17

Your manager wants to block every change with less than 90% coverage. What do you answer?

I would first ask which problem we want to solve, probably defects that reach the users. Coverage helps in one direction: a line that no test ran is certainly not protected. The opposite is not true. I can show it with a small example: a test that calls `days_left(cable, 5)` and checks nothing gives full coverage, and still passes if the result is wrong. With a fixed limit, people under pressure write exactly such tests. So I would propose something else. Show the coverage of the changed lines in each review, and ask for a reason when an important branch is missing. For the rules that cost money when they fail, plant some defects each month and see which survive. If the manager still wants a number, I would accept a rule that coverage does not fall, and review after three months whether fewer defects escaped.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Asks about the aim behind the number
- Explains what low and high coverage do and do not prove
- Predicts how a fixed limit changes what people do
- Offers an alternative that can be measured

**Lesson:** [Line and Branch Coverage](../../../modules/m07/line-and-branch-coverage/README.md), [What Coverage Does Not Prove](../../../modules/m07/what-coverage-misses/README.md)

### Question 18

In your new team, people run the CI again until it is green. How do you change this?

The habit exists because it works in the short term, so I would make the cost visible before I ask for discipline. For two weeks we write down each failure that disappeared with a new run: which test, which message. Usually a few tests cause most of them. I would take the worst one and find its cause together with the team: clock, chance, order of a set, shared state, short timeout. For example, if the message shows two dates, we pass a fixed date and look for a failure that repeats. Sometimes the cause is a real defect in the program, and that example convinces people more than any rule. A test that we cannot repair this week leaves the required run, with an owner and a date, so that red means something again. Then the agreement is simple: a new run is allowed, but only with a record of the cause or a task to find it.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Collects evidence of which tests are unstable
- Looks for the cause of each one, with an example of how to confirm it
- Considers that the program itself may have the defect
- Deals with the habit of the team, and not only with the tests

**Lesson:** [Flaky Tests](../../../modules/m07/flaky-tests/README.md)

### Question 19

You inherit a suite of 800 green tests. How do you find out whether it is good?

The number 800 says little, so I ask three questions and answer each with something that I ran. First, what does it catch? I choose the five most important rules, plant one or two small defects in each, such as `<` in place of `<=`, and count the survivors. I also read the last ten defects that reached the users and ask why no test saw them. Second, what does it cost? I measure the slowest tests, and look at the last changes: if one rule changed and 30 tests had to change, that is a cost. Third, do people trust it? I run it in reverse order, and look at how often the CI failed without a defect. The result is not a grade. It is a short list of decisions, for example: strengthen the discount rules, join the repeated tests of the importer, and repair two unstable tests first.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Measures which defects the suite catches, planted or real
- Looks at the cost in time and in maintenance
- Looks at the trust: order, unstable tests, failures without a defect
- Ends with decisions, and not with one number

**Lesson:** [Judging the Health of a Suite](../../../modules/m07/suite-health/README.md), [Checking a Suite with Planted Defects](../../../modules/m07/planted-defects/README.md)

### Question 20

You must change a function of 300 lines that has no tests, and nobody remembers why it works that way. How do you proceed?

I do not begin by cleaning it. First I ask what exactly must change, so that I protect that part and not all 300 lines. Then I record what the function does today, with characterization tests: I call it with an input, compare with something absurd such as `"?"`, and copy the real answer to the test. I choose the inputs by reading each `if`, and branch coverage shows me the ways that are missing. If the function writes to a database or sends mail, I first look for the smallest change that lets me pass those in. Some answers will look wrong. I write them down and ask, but I do not correct them in the same step, because somebody may depend on them. With the tests green, I make small changes to the structure, run them after each one, and only then add the new behavior, in its own commit with its own test.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Limits the protection to the part that will change
- Records the current behavior before any change
- Does not correct strange behavior silently
- Separates the change of structure from the new behavior

**Lesson:** [Testing Legacy Code](../../../modules/m08/legacy-code/README.md), [Refactoring with Tests](../../../modules/m08/refactoring-with-tests/README.md)

### Question 21

A product has no automated tests and goes live in two weeks. Where do you start?

I start with one hour with the people who know the product, and not with the code. Together we list what may go wrong, and give each line two values, high, medium or low: the impact, and the likelihood, with a fact behind it. For a shop, "an order is charged twice" has high impact, and the payment code changed last week. "The help page has an old logo" can wait. For the first five lines, I choose the cheapest test that would see the problem: a unit test for a calculation, an integration test for data that must be saved. I also want one test that goes through the most important path from start to end, and the suite running in CI from the first day. What we leave out is written down with a reason, so that the decision belongs to the team. I would not promise a coverage number in two weeks.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Orders the work by impact and likelihood, based on facts
- Includes the people who know the business
- Chooses the level of each test by its risk
- Writes down what stays out, and why

**Lesson:** [A Risk-Based Test Strategy](../../../modules/m08/risk-based-strategy/README.md)

### Question 22

Do you use test-driven development? When does it help, and when does it not?

I use it when I can state the next result before I write the code. A discount rule is ideal: 9 units give 0 percent, 10 give 5. I write one case, see it fail for the reason that I expect, write the simplest code, and clean up while the tests are green. It helps me in two ways. The red step proves that the test can fail, and small steps show me a missing case early, such as what happens at exactly 50 units. It also works well for a defect, because the test comes from the report. It helps less when I am exploring, for example with a library that I do not know. Then I try things in a small script, throw it away, and start again with a test. I do not demand it from everybody. What I ask is that each change arrives with a test that somebody saw fail.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Describes the three steps and the purpose of the red one
- Gives a situation in which it helps
- Gives a situation in which it helps less, and what to do then
- Shows judgement instead of a fixed rule for everybody

**Lesson:** [The TDD Cycle](../../../modules/m08/tdd-cycle/README.md)

### Question 23

What do you run for each pull request, and what do you run less often?

For each pull request I run what can say "do not merge this" quickly and reliably: the unit tests, the integration tests with a local database, and the systems that we support. I order them so that the fast ones come first, and I want an answer in about ten minutes, because people stop waiting after that. Everything in this run must be repeatable. A test that calls a service on the internet does not belong here, because its failure says nothing about the change. Less often, for example each night, I run what is slow or depends on others: planted defects made by a tool, the suite in reverse order, a real call to the supplier. For those runs somebody must read the result, or they are useless. If a nightly run finds a defect twice in the same area, I look for a faster test that can find it in the pull request.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Gives a criterion: fast, reliable and about the change
- Keeps out of the required run what depends on other systems
- Gives examples for the less frequent run and says who reads the result
- Considers the time that people wait

**Lesson:** [The Suite in CI](../../../modules/m08/suite-in-ci/README.md), [Fast and Reliable Integration Tests](../../../modules/m05/reliable-integration/README.md)

### Question 24

When do you delete a test, and how do you defend that decision?

I delete a test in two cases: the rule that it checks no longer exists, or another test finds every defect that it finds. A red test is not a reason. If the rule changed on purpose, I update the test, and if I do not know why it fails, I investigate first. For example, a suite had one test that received 5 units and another that received 6. Both are the same kind of input, so I kept the clearer one. A test with 1 unit would stay, because it is a boundary. To defend the decision, I name the rule and the test that still protects it. I plant a few defects before and after, and show that the same ones are caught. This is evidence only for those defects, so I read the rule as well. The reason goes in the commit message, where the next person will look for it.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Names valid reasons: the rule is gone, or the protection is repeated
- Refuses to delete a test only because it is red
- Shows evidence that the protection remains, and its limit
- Records the reason for the next person

**Lesson:** [Maintaining and Removing Tests](../../../modules/m08/test-maintenance/README.md)

## Navigation

[Guide](../../../README.md) · [Back to the questions](../README.md)
