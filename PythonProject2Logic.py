from PyQt6.QtWidgets import *
from Final2 import *


class Logic(QMainWindow, Ui_MainWindow):
    def __init__(self) -> None:
        """Connected buttons to main window if they were to be clicked and set text starting prompt"""
        super().__init__()
        self.setupUi(self)

        self.cont_button.clicked.connect(self.enter_function)
        self.food_button.clicked.connect(self.cuisine_function)

        self.continent.setText("Please choose a Continent to begin.")

    def enter_function(self) -> str | None:
        """This function is called when the user clicks enter button and displays the text"""
        cont_options = ["NORTH AMERICA", "SOUTH AMERICA", "EUROPE", "AFRICA", "ASIA", "AUSTRALIA"]
        decided_option = self.continent_box.currentText().strip()
        if decided_option in cont_options:
            if decided_option == "NORTH AMERICA":
                self.continent.setText(
                    "North American cuisine covers the foods of Canada,\n"
                    "the United States, Mexico, Central America, and the Caribbean.\n"
                    "It blends Indigenous cooking traditions like corn, beans, and\n"
                    "squash with European, African, and Asian influences.\n"
                    "Because the region is so huge, it doesn't have just one style; instead,\n"
                    "it is known for diverse regional dishes ranging from tacos and\n"
                    "barbecue to chowder and meat pies."
                )
            elif decided_option == "SOUTH AMERICA":
                self.continent.setText(
                    "South American cuisine blends Indigenous staples like corn,\n"
                    "potatoes, beans, cassava, and chili peppers with European,\n"
                    "African, and Asian influences across twelve diverse countries.\n"
                    "Flavors range from bright citrus and fresh herbs in coastal\n"
                    "ceviche to slow-grilled meats like asado and hearty stews like\n"
                    "Brazilian feijoada. Everyday favorites also include stuffed empanadas,\n"
                    "corn arepas, and sweet dulce de leche."
                )
            elif decided_option == "EUROPE":
                self.continent.setText(
                    "European cuisine is a diverse collection of regional cooking traditions\n"
                    "centered around meat, dairy, wheat breads, and potatoes. While every country\n"
                    "has its own distinct style, the continent shares a few broad culinary traits:\n"
                    "Southern Europe (Mediterranean). Cooking here relies heavily on olive oil,\n"
                    "fresh vegetables, seafood, garlic, herbs, pasta, and rice.\n"
                    "Northern and Eastern Europe. Colder climates inspire heartier, rich dishes using\n"
                    "butter, animal fats, root vegetables, fermented foods, and slow-cooked meats.\n"
                    "Western Europe. Countries like France and Germany blend these styles, famous for\n"
                    "foundational sauces, cured meats, and a massive variety of cheeses and pastries."
                )
            elif decided_option == "AFRICA":
                self.continent.setText(
                    "African cuisine is a vast, diverse collection of regional cooking styles shaped by\n"
                    "local crops, ancient trade routes, and cultural traditions across five main regions.\n"
                    "Most meals center around hearty, plant-forward staples like yams, cassava, plantains,\n"
                    "rice, and grains paired with flavorful stews, grilled meats, and rich spice blends.\n"
                    "North Africa: Known for aromatic spices, couscous, and slow-cooked stews called tagines.\n"
                    "West Africa: Famous for bold, spicy dishes like jollof rice, peanut soups, and starchy doughs like fufu.\n"
                    "East Africa: Features spongy flatbread, cornmeal porridge, and Indian-influenced curries.\n"
                    "Central & Southern Africa: Relies heavily on cassava, plantains, and leafy greens in the center,\n"
                    "while the south is famous for outdoor barbecues and blended cultural dishes like curried meat pies."
                )
            elif decided_option == "ASIA":
                self.continent.setText(
                    "Asian cuisine is a diverse collection of regional cooking traditions known for\n"
                    "balancing bold flavors: sweet, sour, salty, spicy, and savory (umami).\n"
                    "Most meals revolve around staples like rice, noodles, vegetables, and seafood or meat,\n"
                    "cooked using methods such as stir frying, steaming, and simmering.\n"
                    "Flavors vary widely by region: East Asia relies heavily on soy sauce, ginger, and garlic;\n"
                    "Southeast Asia favors fresh herbs, lime, and coconut milk; South Asia is famous for\n"
                    "rich spice blends and curries; and West and Central Asia feature grilled meats,\n"
                    "flatbread, and aromatic spices."
                )
            elif decided_option == "AUSTRALIA":
                self.continent.setText(
                    "Australian cuisine is a vibrant fusion of Indigenous bush foods, British traditions, and\n"
                    "diverse Mediterranean and Asian influences. Modern Australian cooking focuses on fresh,\n"
                    "high-quality local ingredients, especially coastal seafood and grilled meats.\n"
                    "Iconic everyday staples include meat pies, Vegemite on toast, lamingtons, and outdoor\n"
                    "barbecues. Native ingredients like macadamia nuts, lemon myrtle, and kangaroo\n"
                    "are also widely celebrated alongside a world-famous specialty coffee culture."
                )
            else:
                self.continent.setText(
                    "This option is not valid.\n"
                    "Please choose a Continent."
                )
                return None

            return decided_option
        return None

    def cuisine_function(self) -> None:
        """This function is called when a cuisine is selected and text is displayed after from the selection box."""
        courses_option = ["BREAKFAST", "LUNCH", "DINNER", "DESSERT"]
        chosen_option = self.food_box.currentText().strip()
        chosen_candidate = self.enter_function()

        if chosen_candidate is None:
            self.cuisine_info.setText("Please choose a valid continent first.")
            return

        if chosen_option not in courses_option:
            self.cuisine_info.setText(
                "This option is not valid.\n"
                "Please choose from options below."
            )
            return

        if chosen_candidate == "NORTH AMERICA":
            if chosen_option == "BREAKFAST":
                self.cuisine_info.setText(
                    "Eggs, Bacon & Sausage: Eggs cooked to order (scrambled, fried, or poached)\n"
                    "paired with crispy bacon or breakfast sausage. Pancakes,\n"
                    "Waffles & French Toast: Griddle favorites served warm with butter and\n"
                    "maple syrup, often topped with fruit or paired with fried chicken."
                )
            elif chosen_option == "LUNCH":
                self.cuisine_info.setText(
                    "Sandwiches, burgers, salads, and Mexican staples like tacos and tortas\n"
                    "top the list of North American lunch favorites. People across the continent\n"
                    "also regularly grab pizza, barbecue, leftovers from dinner, and quick global\n"
                    "takeout like sushi or noodles for a midday meal."
                )
            elif chosen_option == "DINNER":
                self.cuisine_info.setText(
                    "Classic American comfort food: like burgers, steak, fried chicken,\n"
                    "and barbecue; alongside Mexican food tops the list for North American\n"
                    "dinner favorites. Pizza and Italian dishes are also massive evening staples\n"
                    "across the continent."
                )
            elif chosen_option == "DESSERT":
                self.cuisine_info.setText(
                    "Ice cream, chocolate chip cookies, brownies, cheesecake, and apple pie top\n"
                    "the list of North America's most popular desserts. Regional favorites like\n"
                    "Mexican carlota de limón, Southern banana pudding, and flaky fruit pies add\n"
                    "plenty of variety across the continent."
                )

        elif chosen_candidate == "SOUTH AMERICA":
            if chosen_option == "BREAKFAST":
                self.cuisine_info.setText(
                    "Often light with coffee, tea, or yerba mate alongside fresh bread, fruit, or\n"
                    "cheesy corn breads like pan de yuca. Arepas (cornmeal cakes stuffed with cheese,\n"
                    "eggs, avocado, or meats) are also a major morning staple in Colombia and Venezuela."
                )
            elif chosen_option == "LUNCH":
                self.cuisine_info.setText(
                    "Traditionally the biggest meal of the day, often featuring hearty mains, stews,\n"
                    "or fresh coastal dishes. Standout favorites include feijoada (Brazil's black bean and pork stew),\n"
                    "ceviche (Peru's citrus-cured seafood), and empanadas for a quick midday bite."
                )
            elif chosen_option == "DINNER":
                self.cuisine_info.setText(
                    "Typically eaten later in the evening and ranges from comforting casseroles and\n"
                    "sandwiches to social grilled feasts. Asado (open-fire grilled meats in Argentina and Uruguay)\n"
                    "and pastel de choclo (Chile's sweetcorn casserole) are classic evening choices."
                )
            elif chosen_option == "DESSERT":
                self.cuisine_info.setText(
                    "Frequently centers on rich caramel, milk, or fruit—with dulce de leche\n"
                    "(caramelized milk spread used in pastries like alfajores or eaten on its own)\n"
                    "leading the way. Tres leches cake, flan, and brigadeiros (Brazilian chocolate truffles)\n"
                    "are also widely loved."
                )

        elif chosen_candidate == "EUROPE":
            if chosen_option == "BREAKFAST":
                self.cuisine_info.setText(
                    "Croissants and pastries: Especially common in France and paired with coffee in places\n"
                    "like Italy (cornetto) as well as bread with toppings: Fresh bread or rolls served with\n"
                    "butter, jam, cheese, or cured meats are staples across much of Europe, alongside full\n"
                    "cooked breakfasts like the English fry-up or large spreads in Northern and Southern regions."
                )
            elif chosen_option == "LUNCH":
                self.cuisine_info.setText(
                    "Pasta and pizza: Italian classics like pasta dishes and pizza rank among the most\n"
                    "widely loved midday and everyday meals.\n"
                    "Sandwiches, stews, and regional plates: Open sandwiches like Danish smørrebrød, heartier\n"
                    "hot meals like schnitzel or steak frites, and casual street favorites like döner kebab or\n"
                    "fish and chips are also popular depending on the country."
                )
            elif chosen_option == "DINNER":
                self.cuisine_info.setText(
                    "Hearty regional mains: Evening meals often feature substantial dishes such as Spanish paella,\n"
                    "French boeuf bourguignon, Swedish meatballs, or grilled meats and seafood in Mediterranean tavernas.\n"
                    "Smaller sharing plates: In parts of Southern Europe, dinner can also center around shared small plates like Spanish tapas."
                )
            elif chosen_option == "DESSERT":
                self.cuisine_info.setText(
                    "Gelato: Creamy Italian gelato is one of Europe's most iconic sweet treats.\n"
                    "Waffles, pastries, and custard tarts: Belgian waffles, Portuguese pastéis de nata,\n"
                    "churros with chocolate, and Viennese pastries like apple strudel or Sacher torte are standout favorites."
                )

        elif chosen_candidate == "AFRICA":
            if chosen_option == "BREAKFAST":
                self.cuisine_info.setText(
                    "Ful medames (slow-cooked fava beans with olive oil, lemon, and spices in North Africa),\n"
                    "shakshuka (eggs poached in spiced tomato and pepper sauce), or mandazi and\n"
                    "puff-puff (sweet fried dough enjoyed across East and West Africa)."
                )
            elif chosen_option == "LUNCH":
                self.cuisine_info.setText(
                    "Jollof rice (spiced tomato-based rice in West Africa), koshari (lentils, rice, pasta, chickpeas,\n"
                    "and tangy tomato sauce in Egypt), or maafe (rich peanut stew served with rice or grains)."
                )
            elif chosen_option == "DINNER":
                self.cuisine_info.setText(
                    "Hearty staples and slow-cooked mains like tagine (spiced stew cooked in a clay pot),\n"
                    "injera with doro wat (tangy teff flatbread with spicy chicken stew in Ethiopia),\n"
                    "or sadza / ugali / pap (cooked cornmeal paired with stews, greens, or grilled meats like nyama choma or braai)."
                )
            elif chosen_option == "DESSERT":
                self.cuisine_info.setText(
                    "Malva pudding (warm, spongy caramelized cake from Southern Africa, often served with custard or ice cream),\n"
                    "makroudh (date- or almond-filled pastries in North Africa), or thiakry (sweet couscous and yogurt/milk dessert in West Africa)."
                )

        elif chosen_candidate == "ASIA":
            if chosen_option == "BREAKFAST":
                self.cuisine_info.setText(
                    "Nasi lemak (Malaysia & Singapore): Coconut-milk rice served with spicy sambal, peanuts, fried anchovies, cucumber, and egg.\n"
                    "Jianbing (China): Savory crepe-like street pancake cooked with egg, sauces, scallions, and crisp dough.\n"
                    "Congee / bubur ayam (East & Southeast Asia): Creamy rice porridge topped with savory meats, herbs, and condiments.\n"
                    "Paratha or idli & sambar (South Asia): Flaky griddled flatbread or steamed rice cakes paired with lentil stews and chutneys."
                )
            elif chosen_option == "LUNCH":
                self.cuisine_info.setText(
                    "Pho & bun cha (Vietnam): Aromatic noodle soup with herbs and meat, or grilled pork served with rice noodles and dipping sauce.\n"
                    "Hainanese chicken rice (Southeast Asia): Tender poached chicken paired with fragrant broth-cooked rice.\n"
                    "Bibimbap (South Korea): Warm rice bowl topped with seasoned vegetables, gochujang chili paste, and a fried egg.\n"
                    "Dim sum (China): Steamed or fried dumplings, buns, and small plates often enjoyed over tea."
                )
            elif chosen_option == "DINNER":
                self.cuisine_info.setText(
                    "Beef rendang (Indonesia): Rich, slow-braised beef simmered in coconut milk and warm spices.\n"
                    "Hot pot (China & East Asia): Bubbling broth at the table for cooking thinly sliced meats, tofu, noodles, and vegetables.\n"
                    "Korean BBQ / bulgogi (South Korea): Marinated meats grilled table-side with rice and side dishes.\n"
                    "Curries & khao soi (South & Southeast Asia): Hearty spiced curries and creamy coconut curry noodle soups."
                )
            elif chosen_option == "DESSERT":
                self.cuisine_info.setText(
                    "Mango sticky rice (Thailand): Sweet glutinous rice topped with ripe mango and sweetened coconut cream.\n"
                    "Mochi (Japan): Chewy sweet rice cakes filled with red bean paste, fruit, or ice cream.\n"
                    "Kulfi & jalebi (South Asia): Dense, creamy frozen milk treats and syrup-soaked fried spirals.\n"
                    "Chè (Vietnam): Sweet, colorful bowls of beans, tapioca, fruit, and coconut milk served warm or chilled."
                )

        elif chosen_candidate == "AUSTRALIA":
            if chosen_option == "BREAKFAST":
                self.cuisine_info.setText(
                    "Vegemite on toast (a salty yeast extract spread over buttered toast) and Weet-Bix are everyday staples,\n"
                    "while avocado on toast and bacon and egg rolls are café favorites."
                )
            elif chosen_option == "LUNCH":
                self.cuisine_info.setText(
                    "Meat pies: flaky pastry filled with minced meat and rich gravy, often topped with tomato sauce are a go-to midday meal, alongside fish and chips."
                )
            elif chosen_option == "DINNER":
                self.cuisine_info.setText(
                    "Chicken parmigiana (crumby breaded chicken with tomato sauce, ham, and melted cheese, served with chips and salad) is a pub staple,\n"
                    "while backyard barbecues feature sausages, steaks, lamb, and seafood like barramundi."
                )
            elif chosen_option == "DESSERT":
                self.cuisine_info.setText(
                    "Pavlova (crisp meringue topped with whipped cream and fresh fruit) and lamingtons (sponge cake squares coated in chocolate and coconut) are iconic sweets."
                )
