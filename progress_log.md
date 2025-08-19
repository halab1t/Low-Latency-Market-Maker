# Progress Log for Market Marker Simulator

The intention of this document is to log decisions made and progress as it happens, so that I can look back and switch things if they become problematic later. I am starting this doc 4 days after starting the Project, so the first few days of decision making are excluded.

## August 16th - Saturday

- Today you got your UI client talking to your engine over sockets (the connection refused error was fixed). Then when the graph window popped up, you hit a Matplotlib GTK4 crash, so we tried switching the backend to TkAgg. That led to missing tkinter/ImageTk issues, which we fixed by explaining how to install python3-tk and either use the system’s python3-pil.imagetk package or reinstall Pillow with pip so ImageTk is available.

Command I used `sudo apt install python3-tk & sudo apt install python3-pil.imagetk` alternative for second command that is allegedly cleaner as pip likely has a newer version `pip install --upgrade --force-reinstall pillow`. Sticking with first command for now because it works.


## August 17th - Sunday

- Today I'm taking it back to basics, I'm realizing I don't understand very well the fundamentals of what I'm trying to build. I need to step back from the code a little and get back to the basics. What I understand so far: a market maker scans the market and essientially finds the best ask (sell) price for a stock, and the best bid (buy) price for a stock, these are the lowest, and highest respectively. The spread, is best ask - best bid. If you have a negative spread, you will lose money. What a market maker does is offer trades on the market on both sides (buy/sell) for a particular stock, to profit off the spread. How the stocks are priced by the market maker is the fun part. You want to make the most money, but you want to price attractively enough that your orders will get filled first. Speed matters here, as pricing depends on the state of the market - which is in a constant flux. 

Pricing also depends on something called depth - which corresponds to the volume of stock available at a certain price, but I don't really understand this yet. 

This made me wonder if there are certain PDEs that describe the market - there are a few, none of which I understand as I haven't looked into them yet. Black scholes (options pricing), Hamilton-Jacobi-Bellman equation which optimizes for largest PnL (Avellaneda - Stoikov model). This HJB seems like the best bet as it is specifically studied for market makers. 

I will revisit the PDEs later. Learning more, it seems like market makers connect to market platforms, which charge fees for trades (these platforms have their own trade matching systems etc.) market makers need to be able to pay the fees for these trades and STILL make money. Essentially, these market makers just publish bids/asks to the market which later are matched by the market engine.

I want to use actual data, it seems the best way to do this is to use crypto data which is free.
