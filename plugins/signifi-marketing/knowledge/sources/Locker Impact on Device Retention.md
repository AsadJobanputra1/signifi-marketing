# Summary:
Asset retention data proving lockers cut device loss (baseline about 7 lost devices per store per year, target about 50% reduction) is due Wednesday for Friday's client presentation, plus a real-time failed authorizations report.



Business Case: Lockers vs. Lost Devices

Goal: show stores with lockers lose far fewer devices than stores without, to unlock further integration work

Track asset lifecycle: inducted, still in locker, out of circulation, returned faulty

Baseline estimate: about 7 devices lost per store per year (23 mil over $2,000 over 1,700 stores)

Target to show: reduction of about 50%; $2,000 device cost still needs confirming

Sample early store lost one device in about half a year, likely saving 15 of the 22 million if extrapolated



Asset Retention Report

Top priority is asset retention, as a summarized per-store view rather than raw transaction records

Current buckets: returned and needs servicing, out of circulation (30 days), lost (90 days); overlapping data bugs being fixed

Need an assets checked out data point so totals equal all enrolled devices, plus totals and percentages per store

Canceled expired status means an admin pulled the device, so it is likely not lost



Final Disposition Tracking

Add reflag count and Vision's last known status for devices in the 90-day (red) table

Proposed "Mark as lost" and "Mark as RMAed" buttons moving rows to confirmed lost or confirmed RMA tables

Prevents lost-device lists piling up month to month; the call stays with Lowes

Swapit integration would add swap records but is a 2027 item, not 2026



Competitor (Arc) Reports and Issue Data

Match at minimum what Arc reports; Arc deck likely already seen by Lowes

Device minimum report should show numbers instead of color intensity; late returns and faulty device stats valued

Issue reason is required but a store-level config; five categories, multiple allowed, stored as a comment on the quote item

Idea to label reports "device management" for parity with Arc; categorization to be discussed at the workshop



Failed Authorizations

251 failed checkouts found, about 140 reported; excluded failures caused by a Signify-side API rate limit set too low

Many failures are users mistyping 7 to 8 digit numbers; 126 across 1,700 stores, keypad sensitivity worth reviewing

Will wants continuous monitoring at any location; rate limit fix on October 28th needs verifying



Next Steps

(Michael Harrison) Send the Arc deck and failed authorizations analysis to the team

(Joey Fleming) Review and approve AJ Jobanputra's pending PRs today

(Joey Fleming) Help get the ServiceNow customer issue across the finish line

(AJ Jobanputra) Draft asset retention summary with checked-out assets, per-store totals and percentages before the workshop

(AJ Jobanputra) Pull issue reasons from quote item comments into the reporting

(AJ Jobanputra) Deliver asset retention data to Michael Harrison by Wednesday

(AJ Jobanputra) Add real-time failed authorizations report to Vision Insights by close of business Wednesday

(Everyone) Attend workshop tomorrow afternoon to review the first draft and report categorization

# Transcript

Michael Harrison: Devices, the de- the percentage of devices you're losing is a fraction, a decimal point.
Joey Fleming:  Yeah, and—
Michael Harrison:  Of what they were— of what they were losing previously without lockers. I need to be able to show that this week.
Henry Hey:  See, you don't want mic? That could be you're onto something. If you take 1,700 stores and you took the average across the 170—
Michael Harrison:  Mm-hmm.
Henry Hey:  —average number of devices per store, take 25 million or 22 million, take a swag, divide by the cost of the device, which would give you lost devices, and then see, at a store level.
Michael Harrison:  Mm-hmm.
Joey Fleming:  How many devices they were losing each and every month. It'd be interesting to see. Because what's the device.
Michael Harrison:  We'll be able to— we'll be— we should be able to show— we should be able to show that with a high degree of certainty.
Joey Fleming:  Right.
Michael Harrison:  Um, again, my pressure to the team is this Wednesday I want to be able to report on this. In a way that.
Joey Fleming:  We should.
Michael Harrison:  Is accurate.
Joey Fleming:  We should have a—
Michael Harrison:  But—
Henry Hey:  Yeah, we should have a workshop then, guys. Mike, to your point, if— if it's Wednesday, we should do a workshop today for 90 minutes and— and with Asad, um.
Michael Harrison:  Go ahead, Michael.
Joey Fleming:  Asad.
Michael Harrison:  I just—
AJ Jobanputra (You):  Yeah, I just—
Joey Fleming:  Oh, there's Asad.
AJ Jobanputra (You):  Yeah, yeah, I should— I should have missed the end.
Joey Fleming:  Oh, sorry.
AJ Jobanputra (You):  Um, so I need a PR from last week that hasn't been approved to, like, do some major updates to this. But what's the data that you need? Can you just go over that again?
AJ Jobanputra (You):  And, and.
Joey Fleming:  Ultimately, I—
AJ Jobanputra (You):  We cut off as I— as I joined the meeting.
Michael Harrison:  Yeah. Ultimately, I want to be able to show the lifes— uh, the lifecycle of the asset, like I put in the WhatsApp message over the weekend. Uh, ultimately, I want to be able to show that we have 5— there should be— here— 5,000 total assets, or let's say it's 4,000 total assets that have been inducted into the system.
AJ Jobanputra (You):  Okay.
Michael Harrison:  Since those assets— since those 4,000 have gone in, we— only 17 of those are no longer in circulation at all. Of those 17, 5 of those were returned one or more times prior to going for known bad issues, and here's what the bad issues are. We also need to start reporting— I probably still have it open.
Michael Harrison:  Oh, no, I closed it.
AJ Jobanputra (You):  So, like, like it's a vendor management exercise, right? You go— you go back to your vendor and say, "Hey, these are all the busted machines that you sold me about— you sold me 17 lemons out of."
Michael Harrison:  No. I als— ultimately, we— I ultimately want to show that we're not losing devices. You know?
AJ Jobanputra (You):  Yeah.
Michael Harrison:  I als— I ultimately want to show that once a device goes in the locker, a dis— in the end, the goal is to show that a store that has a locker loses less devices than a store that doesn't have a locker.
AJ Jobanputra (You):  Right.
Michael Harrison:  To be able to show that, I must show you that when a device goes in the locker, it doesn't— it's— it's still in the locker. So I— I— ideally, we would be able to show, "Hey, your— your first store that's been live for 13 months, that store has inducted 72 devices in the locker. 68 of them are still there." I don't know what that number is.
AJ Jobanputra (You):  Okay.
Michael Harrison:  68 of them are. Of those 4— 4— those 4 that were in there, 3 of those were returned multiple times. We're assuming there's a swap it, but they are going to be able to quickly tell us that, if there was a swap it or not.
Michael Harrison:  We'll eventually be able to do that with integration, sure, but I— I— we're not going to get to a further integration until we get past this business justification.
Joey Fleming:  7 devices per year, Mike, per store.
Michael Harrison:  7 devices per year per store is the number? To get to 26.
Joey Fleming:  Yeah, 20.
Michael Harrison:  Or 22 million?
Joey Fleming:  20. 20. I— I use 23 mil over $2,000 over 1,700 stores a year, quote.
Michael Harrison:  Hmm. So we need to show that. We need to show a reduction.
Joey Fleming:  Yeah.
Michael Harrison:  A reduction in that, probably to the tune of 50% of that.
Henry Hey:  Yeah, because it's winter, winter, chicken dinner, right? On— on that. If you were to baseline that, get— get, uh, the business's allowance on that and get, like, a real cost of device.
Henry Hey:  I use 2,000. I don't know if that's.
Michael Harrison:  See?
Joey Fleming:  How— I think it— I think they are. Um.
Michael Harrison:  So we need to do everything that's on here. I'm not saying we need to mirror how their system functions, I'm not saying that, but we need to at least do, as a— at a minimum, what our competitors do in this space, specifically ours.
AJ Jobanputra (You):  Okay.
Michael Harrison:  Because I can assure you they've seen this presentation.
Michael Harrison:  Arc was going after Lowes pretty hard. Like, they were like— they had, like, lunch waiting for them at the booth at NRF, uh, last year.
Joey Fleming:  They missed one thing.
AJ Jobanputra (You):  Yeah, so this vendor report is part of our weekly report right now.
Michael Harrison:  The demi— the device minimum is— is a part— is a part of our weekly report right now. This, I think we do— this we do well. I think it could be as, you know, a minimum number of devices available at peak, you know?
Michael Harrison:  Is it as digestible as this? I don't— I—
AJ Jobanputra (You):  Mm-hmm.
Michael Harrison:  Like.
AJ Jobanputra (You):  Yeah, it would be nice if we can show the numbers or something better, you know?
Michael Harrison:  Yeah, I think that's— that's— we use kind of a— correct me if I'm wrong— we use, like, a, um.
AJ Jobanputra (You):  Yeah, it's a— it's a color coding system, right? We don't have a number.
Michael Harrison:  Color coding density of color, but we— I think showing the number is probably more relevant than that.
AJ Jobanputra (You):  Yeah.
Michael Harrison:  Uh, intensity of color.
AJ Jobanputra (You):  Okay.
Michael Harrison:  And again, the sense of urgency comes off of, like, now is the time, and we really need— at this stage, we really need another order. This is the one I really like. Uh, late returns percentage, the wrong— uh, wrong device manager returned, like the 1% of members are responsible for 32% of overdue devices.
Michael Harrison:  That's really cool.
AJ Jobanputra (You):  Right, so by associate number of late re— late returns, they need to know shift data or at least what the expected time is.
Michael Harrison:  Well, nobody shifts over 12% or over—
Joey Fleming:  Well, this shift says what, 24 hours?
AJ Jobanputra (You):  It's more than 8 hours or something, it's fine.
Michael Harrison:  Mm-hmm. Yeah, and we could call this out.
Joey Fleming:  Yeah, I mean, they're saying 24 hours, so they're even giving them the benefit of the doubt that, like, well, hey.
Michael Harrison:  Yeah.
Joey Fleming:  They maybe brought it home and you returned it in the morning, but you— you didn't even do that, right?
Michael Harrison:  Mm-hmm.
Henry Hey:  Yeah. Remember, this is— they can't even bring home their— their aprons, right? They're not allowed to.
Henry Hey:  It's interesting how they are. That's correct, right, Mike?
Henry Hey:  If I remember?
Michael Harrison:  Yeah, MSTs and stuff like that, they're— they're definitely a tiered structure, but yeah, ideally they are not leaving with their— with their Lowes vests.
Michael Harrison:  If you— and especially if you work at a single store, most of them do. But this is the stuff— again, I think this is the stuff that really gets— flags faulty devices.
Michael Harrison:  This one too. 50% of devices have issues reported. 95% of reported issues can be resolved locally, which means they— or they go back into the system. But of the devices, you had 100 devices returned this week, or 100 device returns at your store from 22 devices, potentially.
Michael Harrison:  That's valuable, uh, data. What they do with it is— I— I just want us to be presenting it before they ask for it.
Michael Harrison:  Right now, the biggest thing they're looking for is, "I want to see that, uh, the devices aren't beginning."
Joey Fleming:  This is an interesting one.
AJ Jobanputra (You):  Okay, and.
Michael Harrison:  Mm-hmm.
AJ Jobanputra (You):  How do they know if they were, um, not resolved at store?
Michael Harrison:  Because the— the device goes away.
AJ Jobanputra (You):  Okay, so we've got a, um, okay. Yeah, so like— like in our workflow, the device goes away, we— we wait for it to come back for, like, 30 days or 90 days. There's like a lag for us to, like, wait for it to appear somewhere else.
AJ Jobanputra (You):  Is that— it's a business logic thing. We can change it to be, like.
Michael Harrison:  Yeah, and they're probably getting this at inner— at sites where they have integration, or they have integration into those systems, which we would— which we would— could— should be recommending very quickly. I really think we need to— we didn't get to it on the training call last time, um, but I'd really, like, again, like to show them what we believe is the next phase of this in terms of integration. We did this after the 22, but now it's a new team, and now's the time.
Michael Harrison:  Like, we're now— we're not only past the 22, now we're past the phase one, which is what that 150 is. So really getting everything that we can do to help, um, business justification.
Michael Harrison:  So, uh, everybody has this— this Arc deck? That's pertinent to.
Joey Fleming:  This is—
Michael Harrison:  Business.
Joey Fleming:  Can you send it to me, Mike, please? Again?
Michael Harrison:  Glad to.
Joey Fleming:  Copy me too, Mike. I don't recall seeing it.
Henry Hey:  Like it. Nice and clean. Not busy.
Henry Hey:  And— and that's kind of the report. That's kind of the summary reports that I want to pull for this Friday, leveraging the data that we have.
AJ Jobanputra (You):  Mm-hmm.
Joey Fleming:  For Friday or for Wednesday?
Michael Harrison:  I want the data Wednesday so that I can present it to the client on Friday. Because I— there's going to be iterations. I might have follow-up questions.
Michael Harrison:  I'd like to deliver the deliverable on Wednesday. If you got it to me tomorrow, I'd be wowed.
Michael Harrison:  You know? I would take it as soon as we can get it, um, because then we can start painting the story.
AJ Jobanputra (You):  Yeah. So, Joy, I think I have most of the stuff. I just need a quick turnaround on the PRs from last week, and then this will— I'll, you know, I'll require a couple more for this— for some of these things.
AJ Jobanputra (You):  For some of the formatting. Most of the data we have is just slicing and dicing and making it either prettier or, you know, there may be some, uh, data retrieval API changes I need to make.
Joe Gordon:  Going back to Henry's point about having a workshop, do we still want to do that, or do you have enough information, Asad?
AJ Jobanputra (You):  Um, I need— I need those PRs approved. I need, um, a— a workshop would be helpful. Like— like if I do a first draft of it and you're like, "Hey, this is not quite right," or whatever, change some stuff, the— the feedback cycles are kind of helpful because I'm.
Joey Fleming:  Okay.
AJ Jobanputra (You):  Kind of working in a silo most of the time, so it would be helpful.
Joe Gordon:  Yeah. So you want to do that then tomorrow, give you time to do the— get the first draft?
AJ Jobanputra (You):  Yeah.
Joey Fleming:  Okay. I'll set— I'll set something up.
AJ Jobanputra (You):  Yes, please.
Joey Fleming:  All right, thanks.
AJ Jobanputra (You):  Um, 40% of all device issues were a result of poor connectivity that last night, Mike.
AJ Jobanputra (You):  Is that from oodoo? Like, 40% of all issues were with the kiosk or all issues were with the asset?
Michael Harrison:  Issues with the asset as being reported at the UX and captured in our system. You know, device not bro— or device broken due to what?
AJ Jobanputra (You):  Yeah, okay. So we can.
Michael Harrison:  Device returned for technician pickup due to— they have to select one of them there, even if they select others. Right? Isn't— isn't the selection of the why reason a mandatory field, Joey, to continue?
AJ Jobanputra (You):  I don't see it in my dataset.
Joey Fleming:  I think we released that recently, uh, so some of the older, uh, data wouldn't have it.
Michael Harrison:  Yeah.
Joey Fleming:  But the new— I think all the new ones— do you know, Joe, that we put that into.
Michael Harrison:  Yeah.
Joey Fleming:  UX?
Joe Gordon:  It's there. One of my notes is it wasn't consistently applied to the stores. Apparently, it's a, um, store-level configuration.
Joe Gordon:  But all the stores I was at, um, most of them had it set up, and the ones that didn't, I got it set up. Um, but what happens is, uh, Michael and Asad, is they go in, if they report that there's an issue with the phone, say this phone has a problem, uh, they have to require yes or no.
Joe Gordon:  Uh, if they say yes, obviously they have to go in and say, um, sorry, I'm backwards. They ask if the phone okay.
Joe Gordon:  If they say yes, it just goes into the locker. If they say no, they're required to answer one of five questions, and then they have another.
Joe Gordon:  And I forget the questions. They're like, um, broken screen, battery not working, uh, apps not loading, something.
Joe Gordon:  I forget the other two. There's like— there's five categories they can choose, and they have to choose a category.
Joey Fleming:  Store connectivity?
Michael Harrison:  Store connectivity.
Joey Fleming:  Other people?
Michael Harrison:  Yeah, I think possibly. And they— and they can choose multiple. They can— they can choose, like, battery not working and screen broken.
Michael Harrison:  Uh, so they can choose multiple, but they have to choose at least one.
AJ Jobanputra (You):  Okay.
AJ Jobanputra (You):  And, Joey, what table does that go into? Is that one of the new asset disposition tables?
Joey Fleming:  Uh, it's just a comment on the, uh, on— on the quote item.
AJ Jobanputra (You):  Okay. Okay, I'll pull it out of there.
AJ Jobanputra (You):  Uh, and, Mike, just a quick question. Of the stuff that you've seen, what's the first or, like, most important thing to get right?
AJ Jobanputra (You):  I just— I just want to make sure I'm working on things, you know, in.
Michael Harrison:  Asset retention. We got to show since a device goes in the locker, at what percentage are those devices lost? And then what device?
Michael Harrison:  And— and how many ti— it's the life cycle management. Um, you call it, I think, asset retention, but I think it's just, again, showing that, that of a— as of a percentage of devices going into the locker that have been enrolled.
AJ Jobanputra (You):  Yeah, yeah. So today I saw I showed, like, the raw, like, individual transaction records, but not in an aggregate, summarized kind of way.
Michael Harrison:  Here's— if I'm looking at the right thing here.
AJ Jobanputra (You):  Yeah.
Michael Harrison:  So I would look— you would— I would assume that this would be in asset retention, right?
AJ Jobanputra (You):  Yeah, yeah, yeah. So this— so this is returned. Returned and needs servicing.
AJ Jobanputra (You):  And then if you scroll down, then there's out of circulation, which, um, uh, the definition was out of— out of circulation for 30 days. And then the other one is lost.
Michael Harrison:  Which is 90 days.
AJ Jobanputra (You):  Which is 90— which is 90 days. And you could tighten that up. There's some bugs that— that— that these updates will fix this stuff.
AJ Jobanputra (You):  Like, it's got overlapping data, so it's going to fix that. But you want, like, a summarized view of this per store, per location.
Michael Harrison:  So, so is it fair to say that these are— that these— these three numbers would total all the devices that had been enrolled in the system since conception?
Michael Harrison:  Is that fair? Is that a fair assumption?
AJ Jobanputra (You):  Uh, pretty close. There should be also assets checked out, isn't it, in that list? Or so— so checked in or in the checked out or—
Michael Harrison:  Whichever?
AJ Jobanputra (You):  Yeah, yeah. So you just need one— one more data point, and that would be correct.
Michael Harrison:  Okay.
AJ Jobanputra (You):  What's with— what's within associate would be assets checked out. So you don't have that data point. I can add that in.
Joey Fleming:  For sure.
Michael Harrison:  Yeah.
AJ Jobanputra (You):  Right? And then that's probably.
Michael Harrison:  For sure, for sure. Yeah, let's get that one. Let's get that added in there.
Michael Harrison:  And then, uh, obviously, I think we should be able to— once we have this, yeah, then of course— then there should be a total up here, right? And then if I was to go into a store and do one location, it should show me that, like, above these datas or— or above these points, and you have your fourth one here, there should be per— it should show percentages.
Michael Harrison:  You know, you have 4% of, uh, or 1% or whatever that is, because I think it's going to be very low, and I think that very low number shows well. I don't think— I know that it will.
AJ Jobanputra (You):  Okay.
Michael Harrison:  And I don't understand why this— I don't understand when I switch to one location. Is this a bug?
AJ Jobanputra (You):  Uh, no, I think that one should not have data. Is 34 and, uh, 13, uh, activated yet?
Michael Harrison:  Yeah. This is a local floor discount.
Joey Fleming:  I— I think that just means that they're— they're— it hasn't— they haven't even been there for 30 days, so there's no chance that they have assets that have not been returned in 30 days.
Michael Harrison:  No, they've been there a long— they've been there a long time.
Joey Fleming:  Oh, this one? Okay.
Michael Harrison:  They're— they're our first five store— or our first— I'm sorry, our first 22 stores. So is this one. And this data can't be right.
Michael Harrison:  This is— there's only five assets in the entire store. Oh, it's not showing the checked out.
Michael Harrison:  So or how many an employee has.
AJ Jobanputra (You):  Yeah, yeah, it's not showing the checked out.
Michael Harrison:  But at least there's data there. But we see— we can see here that they've— you know, they've lost one device. This store has.
Michael Harrison:  And they've— they've been live, you figure, half the year.
Joey Fleming:  Unless they were swapped.
Michael Harrison:  So if Henry's numbers are right and each store, to get to that number, was losing on average seven devices, this store's only lost one in half a year. Let's say they're going to lose two. That's still— two of seven.
Michael Harrison:  You— you know, you've taken that. If you use that as, uh, a multiplier across all the locations, you— you're still saving 15 of that 22 million.
Joey Fleming:  But we'd even need Lowes to confirm that that device wasn't.
Michael Harrison:  Was indeed lost. It may not have been— for sure, it may not have been lost at all.
AJ Jobanputra (You):  Yeah, because the canceled expired means what? Like, some of this data, I'm not sure what it— canceled expired means an admin. So its last known state was— was— is somebody canceled expired it.
Michael Harrison:  Yeah, that means they probably pulled it out of the locker because it was a bad one. So this isn't a lost device.
AJ Jobanputra (You):  This is—
Michael Harrison:  So you have zero.
Joey Fleming:  Yeah, so that means— that means that the last person who touched it had admin access, which means they were store manager, which means that that— that device, yeah, probably wasn't lost at all, if that was the last status that we— and that— I think that was— to— to Mike's point with the— his— his message, uh, over the weekend was, for these ones here, what we want to report on, number one, is, like, how many times did they say that was bad? And then, yeah, what— what's our
Joey Fleming:  last known disposition of this device, right? Like, was it picked up by a manager? Was it checked out and never checked back in?
Joey Fleming:  Was it— like, so— so we should be able to, um, like, report on that.
Michael Harrison:  Well, it lo— would it last status?
Joey Fleming:  Add the— sorry, yeah. I need to add a comment for what its last status was, because that non— non-circulation, if its last status was pending technician pickup. Yeah.
Joey Fleming:  But then ideally, though, we also would give the store manager somebody the ability to mark the final disposition of the asset, saying, "No, this asset went and swapped it," or, "This asset."
Michael Harrison:  Yeah.
Joey Fleming:  Like, just so that you could get rid of it from the list. Because the thing is, if we're sending them reporting on this, and we send them, "Oh, here's your 17 lost devices," right? And then, uh, next month we send them, "Well, here's your 23 lost devices," and that includes the— the 17 where they already told us which ones.
Michael Harrison:  Yeah.
Joey Fleming:  Were actually lost and which ones weren't. Like, it's just going to build, and it's going to become just a huge pile of garbage, right? Like, so we need to be able to also have an additional column here where we— we mark out our— once we've confirmed the last disposition of the device, we need to be able to— to close it out and say that, "No, this— this—" or we need to be able to say, "This device was lost," or, "This device was RMAed," right?
Joey Fleming:  Like, we need to be able to— to— to differentiate those, because otherwise, again, the reporting's just going to get annoying when we keep sending them lists of devices and asking them, "Hey, were these lost?" Or we have to keep— start keeping track.
Joey Fleming:  The SDMs start have to keep, you know, massage the data out of the system, which makes no sense, right? Like, so we need to make sure that that data is in the system, which means we need a place to put it.
Michael Harrison:  Yeah, that's where—
Joey Fleming:  And then—
Michael Harrison:  And then—
AJ Jobanputra (You):  And then—
Michael Harrison:  BOPIS comes in. Sorry, go ahead. I— sorry.
Joey Fleming:  There's an asset table now. Remember that, uh, that Alex, uh, did that enhancement. So— so we do have an asset record.
Joey Fleming:  Instead of just each service or with— that's linked by— by the asset tag, we now have a proper asset record where we can store information like that.
AJ Jobanputra (You):  Yeah, but do you— do you have the—
Joey Fleming:  Like, the number of times it was returned faulty and—
Michael Harrison:  Yes.
Joey Fleming:  No, this would be— well, what I'm saying is that we would need to add the column to— to store that. And we need something in this portal UX where they could say, "Oh, for the 90-day table, they should be able to have an editable cell in that table where they can flip that and— and just easily just mark it as— as lost or RMAed."
AJ Jobanputra (You):  Okay.
Joey Fleming:  To get it out of the list. Then that should take it from the lost table, from the— or from the 90-day table to the final disposition table as— and then there should be a table of actual lost devices, confirmed lost devices, and the table of confirmed RMA devices, so that they then come out of that red table. The red table is things that they need to— that— to— that— that were not— that are potentially— we're— we're firing the flare with that— that red table, right?
Joey Fleming:  Once they've gone in and said, "Oh, no, this— yeah, that was lost," or, "No, it was RMAed," then— then we should put it somewhere else in— in those lists, proper lists.
AJ Jobanputra (You):  Joey.
Michael Harrison:  Who's saying that?
Joey Fleming:  And that could just be a button then. Like, there could be a button on that— on these rows, there could be a button that says, "Mark as RMAed," or, "Mark as lost," right? Like, two buttons.
AJ Jobanputra (You):  Yeah, and, and, Joey, just a follow-up question, because I don't— I haven't been— like, I'm still waiting on Side to send me this, like, a copy of that from, like, I guess Thursday or Friday. Um, that button to change or manipulate the state, does that already exist in the portal or on the kiosk side? Or is—
Joey Fleming:  No, no, no. I'm saying it needs to go in that red table that you— that— the— the 90-day table.
AJ Jobanputra (You):  I don't want to be fighting with another application that's managing states. It's only in this new system.
Michael Harrison:  Well.
AJ Jobanputra (You):  Okay.
Joey Fleming:  Yeah.
Joe Gordon:  The— the store level sets the state from the standpoint of it needs to be taken out for technician pickup, but that's the only state they set at the store level. They don't do anything else.
AJ Jobanputra (You):  Okay. Yeah, that's.
Joey Fleming:  And again, it would be— we would also add the information to the table as well, that— that's, like, yeah, the number of times it was reflagged as broken, and the— and our last known— like, what is— and what is the system's— what's Vision's last known status of that asset, right? Because that will help— help inform, you know, whether you mark it lost— lost or RMAed, right? But still, that would be up to the— uh, to— to— to Lowes in the end.
Joey Fleming:  We don't want to call their la— the devices lost or RMAed. That— that's— that— that goes— that's their action.
Joey Fleming:  Unless they've confirmed to us and we say, "Okay, yeah, we'll— we'll mark them," if they want to do it that way or if they want to just self-service it through the portal.
Michael Harrison:  And I see that they have too many devices.
Joe Gordon:  Well, this is where the integration with Swapit comes in handy, because if they— if it isn't our— you know, from the conversation with the store people, um, they were talking about if they could put the— a phone in the locker and say, "This phone needs to be swapped," and have that integration with Swapit, then we would have that record to know that the phone was being swapped at least. It wouldn't cover lost devices.
Joey Fleming:  Yeah, yeah. But we're talking 2027 there, right? And now.
Michael Harrison:  Yeah. No, yeah.
Joey Fleming:  Here— here we're talking 2026.
Michael Harrison:  Down the road, yeah. Yeah, I know.
Joey Fleming:  Yeah.
Joe Gordon:  But just something for Michael to think about when— in his conversations, that it'll give them some— it'll give them more information or more accurate information if we want to do integrate with Swapit. Yeah.
Michael Harrison:  Okay.
Shamira Jaffer:  So Asad, one of the things you said you're waiting for approval. You're waiting for something. Who— who are you waiting for?
Shamira Jaffer:  Is that— is that Joey— Joey's team?
AJ Jobanputra (You):  Yeah. The current build we're looking at's, um, like, probably about two weeks old. Um, there's a— there's a fairly significant update, at least from my side.
AJ Jobanputra (You):  Um, it's— a lot of it's under the cover of the plumbing stuff, but a lot of it's like cosmetic, just making— cleaning up the way the UI works. Um, so I need— it's just— just Joey to, like, review and approve.
AJ Jobanputra (You):  Um, and then the next part is, um, once that's done, some of these— like, changing the fields or the terminology, because some of it's unavailable and returned or whatever. I can change that terminology.
Shamira Jaffer:  Well, Joey, Joey, what's the— what will be the timeline to— to review that? Because that— you're saying that's, uh.
Joey Fleming:  That's today. It was always today. That— that's on— on track.
Shamira Jaffer:  Oh, perfect. Perfect. So that's good.
Joey Fleming:  Process. There's no delays. Um, yeah, it's, uh— I'm— I'm fighting with my laptop right now.
Joey Fleming:  It's just not even working, but I, uh, I'll— I'll get it up and then I'll get back on track today.
Shamira Jaffer:  Perfect. So then once you have that, um, then what? Then what's the next step based on the conversation today?
AJ Jobanputra (You):  Um, I can go through it and, um, yeah, just— just, like, like, for me, it's just implementing one by one.
AJ Jobanputra (You):  Like, I'm keeping track of the list of the features. Um, I'll do a little bit of planning and review and update that stuff.
AJ Jobanputra (You):  Um, if it's urgent, I can probably give you some updates, maybe by— by, like, end of day. If you want to do a checkpoint or something, I can do that too.
AJ Jobanputra (You):  If you want to do, like, a daily checkpoint, kind of like a overall, just hammer out these things, that's no problem.
Shamira Jaffer:  Okay. Perfect. So that, um, yeah, I like the— the two of you working really closely that way.
Shamira Jaffer:  And, um, and then, um, I know Henry's got some ideas. So you can— I mean, there are people in the office.
Shamira Jaffer:  I think Henry, uh, if Joe can put— you know, if you guys can put this together. But I love the idea, um, of being able to go and give them really good information that's like, "Oh my God, we better get these out faster," right?
Shamira Jaffer:  That's all we're trying to do here is give them something really tangible. I know you had looked at the reports on that brochure, and you had added some more to our reports.
Shamira Jaffer:  But those guys at ARC have been working with this for a long time. So, you know, if there's any way, like, you know, we— we can save ourselves a lot of time if we look at the reports they have, because they have learned over time, right?
AJ Jobanputra (You):  Yeah.
Shamira Jaffer:  We have to— we have to loop through them.
AJ Jobanputra (You):  Okay.
Shamira Jaffer:  Good conversation.
Joe Gordon:  Yeah, and Asad, I just put in— in all our— all of our calendars a meeting for tomorrow afternoon. It was the first time I could get.
AJ Jobanputra (You):  Okay.
Joe Gordon:  For the, uh, workshop. Oh, sorry, I didn't add John. Sorry, I didn't put John on it.
AJ Jobanputra (You):  Okay.
Shamira Jaffer:  I— I think even if you had a smaller group and had it earlier, but it depends. How much time does Asad need before he can meet? Because he's— he wants to do some work and.
AJ Jobanputra (You):  Yeah.
Shamira Jaffer:  I think, um, Joey, one thing is, with all this Lowes stuff, which is really important, let's figure out service now. Like, it— that would be a real heartache if we— uh, if we lost them and we just keep screwing up from a hardware perspective and other perspectives. So if we can at least get them past this.
Shamira Jaffer:  I know she was really adamant. She wanted a solution today.
Shamira Jaffer:  So if we get that one across the finish line, that would be great too.
Joey Fleming:  Yeah.
Shamira Jaffer:  All right. I'm going to hang up. I got another call right now.
AJ Jobanputra (You):  Okay.
Shamira Jaffer:  Thanks.
Joe Gordon:  All right, Asad, to her note, do you want to put something in for today or early tomorrow?
AJ Jobanputra (You):  Yeah, yeah. Anything else? Um, one thing— I— I'm going to go on other topics.
AJ Jobanputra (You):  One thing I can— if you want to just spitball some ideas here. Um, what if we called a feature device management?
AJ Jobanputra (You):  Like, one of the apps, we have asset— we have our asset management app, and we have a device management app as a sidecar app, so at least from a feature parity comparison, you know. Um, ARC has a device management thing, and we also have something that's called device management, and then we can shove these reports in there.
AJ Jobanputra (You):  At least from a marketing perspective, we're in the right category. We're just putting the same reports into— under a different heading.
AJ Jobanputra (You):  But we've got, you know, feature parity, at least— at least in name.
Michael Harrison:  So within the Insights app?
AJ Jobanputra (You):  Yeah, like, like Insights.
Joey Fleming:  I think the important part is that the— that the reports and data are there. I mean, we— we don't have to— to necessarily copy their naming. Like, if we have it under retail asset management, um, and, you know, the reports are named, um, intuitively, and the data is there and you can go and grab it, I think that's the most important thing, is just that there's somewhere to go and get the data.
Joey Fleming:  We can talk about the organization, you know, after.
AJ Jobanputra (You):  Okay.
Joey Fleming:  What makes sense.
AJ Jobanputra (You):  Okay. Because I can see them saying, "Oh, I need at least an embedded situation." They say, "Oh, Signify doesn't have device management."
Joe Gordon:  Yeah, we need to— yeah, your point's valid. Um, I think it's not just that one piece, but we should probably look at the categorization. Because I noticed— I think that would be a good— good thing to do.
Joe Gordon:  We can talk about it in the workshop as well, just if there's better categories we can use.
AJ Jobanputra (You):  All right. Okay.
Michael Harrison:  Yeah. But no, but it's a good point. Good point.
AJ Jobanputra (You):  Okay. All right, guys. I'll get to work.
AJ Jobanputra (You):  Um, Suiza just sent me a copy of the Lowes database, so I should have the asset table, um, now. So I'm going to end here and store it locally and get it going.
Michael Harrison:  Oh, and then, Asad, did you— were you on— were we talking about the authorizations?
AJ Jobanputra (You):  No, it's the authorizations.
Michael Harrison:  So being able to show, um, failed authorizations. Like, uh, here. Damn, I should have forwarded you this.
AJ Jobanputra (You):  Oh, I— I have a report for failed authorizations.
Michael Harrison:  Let me send you— let me send you this. So I sent this over to the team this morning. I'll actually forward this to you too, Joey.
Michael Harrison:  John, you're already on it as well as Joe. This is the analysis.
Michael Harrison:  And again, just us girls talking here, we fudged these numbers to make us not look as bad.
AJ Jobanputra (You):  Okay.
Michael Harrison:  By 40%.
AJ Jobanputra (You):  Yeah, so.
Michael Harrison:  So we removed— we essentially removed all the—
AJ Jobanputra (You):  I've seen your screen. I'm not sure if you—
Michael Harrison:  I'm— I'm emailing it to you, bud. Hold on. I don't move as fast as you do, man.
Michael Harrison:  We— this is a well-known fact. I do not move as fast as you.
Michael Harrison:  Um, Joe, Asad, Joey, just hit forward on that. I'm sharing my screen.
Michael Harrison:  So ultimately, uh, well, we had a complaint from one of the, uh, store— this is actually one of our program leadership team members. Um, it's like, uh, Mark and Hope's boss, Melissa, went to a store, tried logging in multiple times, and she had to log in three times before it would work.
Michael Harrison:  That's what started this. And Will, again, every time an issue is brought up, he wants to know why it happened and how we're going to manage it at scale.
Michael Harrison:  He— he's said those two things 12 times.
Michael Harrison:  I'm not exaggerating. In— in two weeks.
Michael Harrison:  Every call. If— if there's an issue brought up, he says, "What is the— we have to understand exactly why it happened and how we're going to manage it at scale."
Michael Harrison:  So this thing— issue with people logging in multiple times. So we had Angelina look at that store and run the data on it.
Michael Harrison:  Now, his first pool of this actually showed this. Give me just one second.
Michael Harrison:  I talk bad about Joey a lot in chats. I don't want him to see this.
Michael Harrison:  So the first one he pulled actually showed— this is the real data. It happened, um, another hundred and some odd times where— where it was our system and— and some threshold.
Michael Harrison:  So there were, uh, 251 failed checkouts. We ended up only reporting on, like, 140.
Michael Harrison:  Because we got rid of these unable-to-verify Vision customer record. Uh, we— it was caused by an API rate limit on the Signify side.
Michael Harrison:  It was set too low. Once the limit was reached, badge-in requests failed.
Michael Harrison:  So people would come up, they would type their number in, and they would— it wouldn't work. Um, but he also did a really good analysis on— and there's a real issue here from a user experience that they're typing their number in wrong a lot, and they're missing it by one or two characters.
Michael Harrison:  Well, Will is saying— and this was his argument, and he said it again today— it's a hard sell to just say that people are mistyping their number. And that's why we're getting this feedback.
Michael Harrison:  He's partly right in that prior to October 28th, half of those were actual issues. But he is also— he's wrong in that there are a lot of people that mistype their stuff.
Michael Harrison:  It's not a four-digit— it's not a four-digit PIN. When you have eight digits— and I mess up my ATM PIN, and it's been the same for 21 years.
Michael Harrison:  I still mess it up sometimes. So when you have somebody entering in a seven to eight-digit PIN, they're going to— and especially people who are moving fast, you know, and don't probably care as much, um, they are— you are going to have that, where they have to type their in.
Michael Harrison:  And here's this— like, you can see this person did this three times. They keep missing a six each time.
Michael Harrison:  October 8th, they did it. October 20th, October 27th.
Michael Harrison:  So this person is going to say, "Man, every time I go up, I have to log in multiple times."
AJ Jobanputra (You):  Yeah.
Michael Harrison:  Well, it's because they have a— you know, they don't like the number six.
AJ Jobanputra (You):  Yeah. Or maybe it's—
Joey Fleming:  Like, like the— the numbers that worn off, or they don't have glasses on, or something weird, you know, like.
Joe Gordon:  I don't want to— I don't notice this, uh, six, three, or common— common numbers. It's just— I think we're just not catching them when they hit it, honestly. Because I've watched people do it, and I've had the same issue when I'm typing the numbers.
Joe Gordon:  I mean, even— we've made the keyboard larger. We have done that.
Joe Gordon:  But it's still small compared to the size of the screen. And people are in a hurry.
Joe Gordon:  And like you say, they're typing in— you know, when I was typing in Angie's code, um, every single time, I screwed her code up multiple times. I had to— you'll find— if you look at the stores I did, uh, last week, you'll see a bunch of re-entries of Angie's— Angie's code because I screwed it up.
Joe Gordon:  Um.
AJ Jobanputra (You):  Or there's a lot of feedback about your stores, Joe, this past week.
Michael Harrison:  Even now that Shamir is not on. You know what I mean? Some, some gave you a C-minus as an installer.
AJ Jobanputra (You):  What do you mean?
Michael Harrison:  I said— I said C— I said C-plus all day, but C-minus was the general consensus. Uh, I think you're— you're onto something. Is there a sensitivity issue here that we could look at, potentially?
Michael Harrison:  Uh. Yeah.
Michael Harrison:  We've— we've gotten that feedback, Joey, and we've made it much better, I think. But is there room for improvement there?
Joey Fleming:  Yeah.
Michael Harrison:  I'd like to see this across the— like, because you're— because this isn't a— this isn't a small number. This wasn't even a full month either.
AJ Jobanputra (You):  Yeah.
Michael Harrison:  So we had 126 across 1,700 stores. That's a lot of end users having to type their number in multiple times. So it's worth— it's worth taking a look at, for sure.
Michael Harrison:  But it's also— we've objectively told them with data, yes, there is people not typing in their number. Uh, and some people miss it a lot.
Michael Harrison:  This person three times. Uh, this person four times, twice on the same day.
Michael Harrison:  Uh, and the same thing. They keep missing the one.
AJ Jobanputra (You):  Yep.
Michael Harrison:  So I sent this over. But again, I sent this again for reference, so when we're all in conversation, I did not send this. I told him, "That's too many.
Michael Harrison:  We don't need a bad look right now. Scrub the data.
Michael Harrison:  Leave a small percentage in there that shows that they're still recognizing that there was an issue, but a much smaller one, because we've already fixed it anyway, supposedly." I want to make sure that we are correct and— and that we did fix it on the 28th.
Michael Harrison:  For sure. We shouldn't see any more of these since then.
Michael Harrison:  Um, but, uh, what I want to be able to show is how many failed— how many failed authorizations. And Will— because what— what Will's follow-up to this was, uh, my bigger question will be on how we can continuously monitor this for at any location.
Michael Harrison:  I said per our conversation, like, live before you joined, Asad, I had asked Joey about this, and he said we could add it to— add it to Vision Insights. And I said we can add this to our Vision Insights platform and have it be able to be viewed and pulled in real-time by close of business Wednesday.
Michael Harrison:  He said that would be perfect.
Michael Harrison:  So now you just have to make it real. Do you understand what they asked, Asad?
AJ Jobanputra (You):  Uh, yeah. I think so.
Michael Harrison:  All right. Perfect. Cool.
Michael Harrison:  All right, gentlemen. I'm going to drop.
Michael Harrison:  Try to move some more product.
AJ Jobanputra (You):  Okay.
Michael Harrison:  All right.
AJ Jobanputra (You):  Sounds good.
Michael Harrison:  Anything else?
Joey Fleming:  All right.
Michael Harrison:  Yep.