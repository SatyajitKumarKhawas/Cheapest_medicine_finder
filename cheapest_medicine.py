import os
import re
from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.duckduckgo import DuckDuckGoTools

# Set up API key (replace with your actual key)
os.environ["GROQ_API_KEY"] = "your_actual_groq_api_key_here"  # Replace with your real key

class MedicinePriceAgent:
    def __init__(self, api_key=None):
        """Initialize the Medicine Price Comparison Agent"""
        if api_key:
            os.environ["GROQ_API_KEY"] = api_key
            
        # Define the model
        self.model = Groq(id="llama-3.1-8b-instant")
        
        # Create agent with enhanced instructions for price comparison
        self.agent = Agent(
            model=self.model,
            tools=[DuckDuckGoTools()],
            instructions="""
            You are a medicine price comparison assistant. Your task is to:
            
            1. Search for medicine prices from multiple online pharmacies and e-commerce websites
            2. Extract specific price information with currency
            3. Include website names and links where prices were found
            4. Compare prices and identify the cheapest option
            5. Present results in a structured format
            
            When searching:
            - Use specific search terms like "medicine_name price online pharmacy"
            - Look for multiple sources (at least 3-5 different websites)
            - Include popular pharmacy websites and e-commerce platforms
            - Extract exact prices, not ranges
            - Note any special offers or discounts
            
            Format your response as:
            **MEDICINE PRICE COMPARISON RESULTS**
            
            **Medicine:** [Medicine Name]
            
            **Price Comparison:**
            1. **Website Name** - [URL]
               - Price: ₹[Amount]
               - Additional Info: [Any discounts/offers]
            
            2. **Website Name** - [URL]
               - Price: ₹[Amount]
               - Additional Info: [Any discounts/offers]
            
            **CHEAPEST OPTION:** [Website Name] at ₹[Amount]
            
            **Note:** Prices may vary based on location, quantity, and current offers. Always verify prices on the actual website before purchasing.
            """
        )
    
    def search_medicine_prices(self, medicine_name, quantity="10 tablets"):
        """
        Search for medicine prices across different websites
        
        Args:
            medicine_name (str): Name of the medicine (e.g., "Paracetamol 650mg")
            quantity (str): Quantity specification (e.g., "10 tablets", "strip")
        
        Returns:
            str: Formatted price comparison results
        """
        search_query = f"Find prices for {medicine_name} {quantity} from different online pharmacy websites and e-commerce platforms. Compare prices and show the cheapest option with website links."
        
        print(f"🔍 Searching for {medicine_name} prices...\n")
        
        # Get response from agent
        response = self.agent.run(search_query)
        return response.content
    
    def search_multiple_medicines(self, medicine_list):
        """
        Search prices for multiple medicines
        
        Args:
            medicine_list (list): List of medicine names
            
        Returns:
            dict: Results for each medicine
        """
        results = {}
        for medicine in medicine_list:
            print(f"\n{'='*60}")
            print(f"Searching for: {medicine}")
            print('='*60)
            results[medicine] = self.search_medicine_prices(medicine)
            
        return results

def main():
    """Main function to demonstrate the medicine price agent"""
    
    # Initialize the agent
    # Replace with your actual Groq API key
    api_key = input("Enter your Groq API key: ").strip()
    if not api_key:
        print("❌ API key is required!")
        return
        
    try:
        agent = MedicinePriceAgent(api_key)
        
        while True:
            print("\n🏥 MEDICINE PRICE COMPARISON TOOL")
            print("="*50)
            print("1. Search single medicine price")
            print("2. Search multiple medicines")
            print("3. Exit")
            
            choice = input("\nSelect option (1-3): ").strip()
            
            if choice == "1":
                medicine_name = input("\nEnter medicine name (e.g., 'Paracetamol 650mg'): ").strip()
                if not medicine_name:
                    print("❌ Medicine name is required!")
                    continue
                    
                quantity = input("Enter quantity (default: '10 tablets'): ").strip() or "10 tablets"
                
                try:
                    result = agent.search_medicine_prices(medicine_name, quantity)
                    print("\n" + "="*80)
                    print("SEARCH RESULTS:")
                    print("="*80)
                    print(result)
                except Exception as e:
                    print(f"❌ Error searching prices: {str(e)}")
                    
            elif choice == "2":
                print("\nEnter medicine names (one per line, press Enter twice to finish):")
                medicine_list = []
                while True:
                    medicine = input("Medicine name: ").strip()
                    if not medicine:
                        break
                    medicine_list.append(medicine)
                
                if not medicine_list:
                    print("❌ No medicines entered!")
                    continue
                
                try:
                    results = agent.search_multiple_medicines(medicine_list)
                    
                    print("\n" + "="*80)
                    print("COMPREHENSIVE PRICE COMPARISON RESULTS")
                    print("="*80)
                    
                    for medicine, result in results.items():
                        print(f"\n{'-'*60}")
                        print(f"MEDICINE: {medicine.upper()}")
                        print(f"{'-'*60}")
                        print(result)
                        
                except Exception as e:
                    print(f"❌ Error searching prices: {str(e)}")
                    
            elif choice == "3":
                print("👋 Thank you for using Medicine Price Comparison Tool!")
                break
                
            else:
                print("❌ Invalid choice! Please select 1, 2, or 3.")
                
            input("\nPress Enter to continue...")
            
    except Exception as e:
        print(f"❌ Error initializing agent: {str(e)}")
        print("Please check your API key and internet connection.")

# Example usage functions
def quick_search_examples():
    """Quick examples for testing"""
    
    # Example medicines to search
    example_medicines = [
        "Paracetamol 650mg",
        "Crocin 500mg", 
        "Dolo 650mg",
        "Aspirin 75mg",
        "Vitamin D3 60000 IU"
    ]
    
    print("Example medicines you can search for:")
    for i, medicine in enumerate(example_medicines, 1):
        print(f"{i}. {medicine}")

if __name__ == "__main__":
    print("🏥 Medicine Price Comparison Agent")
    print("This tool helps you find and compare medicine prices from different online sources.")
    print("\n⚠️  IMPORTANT NOTES:")
    print("- Always verify prices on the actual website before purchasing")
    print("- Prices may vary based on location and current offers") 
    print("- This tool is for comparison purposes only")
    print("- Consult healthcare professionals for medical advice")
    
    quick_search_examples()
    
    print(f"\n{'-'*60}")
    main()