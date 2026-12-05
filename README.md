# WorldHello
This is a one year challenge I'm going to be embarking on where I will be completing one project every week. 

I hope you enjoy, some weeks will be alot easier than others but I want to push myself to create one new thing every week.  

## Week 6
- Random Walker:
  A small one using Python's built-in turtle module. Each step it picks a random number from 1 to 4 and either moves forward, moves backward, turns left or turns right, changing the pen colour (blue, black, red, green) depending on the move. The path it draws ends up as a random scribble across the screen.

  Skills:
  - Python
  - turtle graphics
  - Randomness (random module)

## Week 5: June 30th
- DeepFake Detector:
  Took what I learned from the breed classifier and pointed it at a harder problem: telling real faces from AI-generated ones. Trained a ResNet34 with fastai on a real vs fake face dataset (train / valid / test split, 20,000 test images), used lr_find() to pick a learning rate and fine tuned for 3 epochs. Got the error rate down to about 0.26% on the validation set.

  Then tested it on 5 newer AI-generated faces I found myself and it was basically a coin flip. My take is that the training data is quite old and deepfakes have moved on a lot since then, so the model learned to spot old-style fakes rather than modern ones. Could also be some overfitting. Next time I'll use SaveModelCallback to keep the epoch with the lowest valid_loss instead of just the last one.

  Skills:
  - Python
  - fastai
  - Transfer learning
  - Confusion matrix / top losses to inspect mistakes
  - Exporting a trained model

## Week 4: June 27th
- Image Classifier:
  Wanted to actually train a model this week instead of just calling someone elses API. Used the Oxford-IIIT Pet dataset through fastai and started simple, cats vs dogs. The dataset filenames have a quirk where cats start with a capital letter and dogs are lowercase, so wrote a quick function off that, trained a ResNet34 for one epoch and somehow ended up at 0.8% error rate. Yeah that felt pretty good.

  Then levelled it up to full breed classification across 37 breeds. Used regex to pull the breed name out of the filenames, ran lr_find() to find a decent learning rate, fine tuned for 3 epochs and got it down to around 4.4% error rate. Also picked up that if valid_loss starts climbing while train_loss keeps falling you've gone too far and the model is just memorising at that point.

  Also tried scraping my own dataset for a forest vs bird classifier but gave up on that, the images were way too noisy and irrelevant to be useful so stuck with the ready made dataset.

  Ended the week by deploying the breed model to Hugging Face with a Gradio interface so its actually live and has an API too.

  Skills:
  - Python
  - fastai
  - Transfer learning
  - Regex
  - Gradio / Hugging Face

## Week 3: June 22nd
- Stock Visualizer:
  Wanted to get into data after a couple of weeks of pure logic-building. Pulled real
  stock data and plotted price against trading volume on a dual-axis chart, then
  pushed further and compared % price change across multiple tickers (AAPL, TSLA, NVDA).

  Skills:
  - Python
  - pandas
  - matplotlib
  - Working with real-world data (yfinance)

## Week 2: June 15th
- Bank Branch System:
  Exam prep got alittle piled up this week and ran short on time so felt like keeping it basic and hitting up the fundamentals again so did a little objet orientated programming :)

  Very Basic I had to build 4 classes:
  - BankAccount — the base account with deposit, withdraw, and balance
  - SavingsAccount — inherits from BankAccount, adds an apply_interest method
  - Customer — has a name and a list of accounts, can open new ones
  - Bank — manages all customers, can add/find customers and report total funds held

  Skills:
  - OOP
  - Python
  - HTML + CSS + JS

  EDIT:
  It felt alittle too basic so working on making it a web app 


## Week 1: June 8th
- NSFW Detector - LMAO was tryna make a hotdog detector but no image classfication models were deployed on Hugging Face and this was the first avaliable one, I'm not a weirdo.

  Skills:
  - APIs
  - Python
  - HTML + CSS
  - JavaScript 
