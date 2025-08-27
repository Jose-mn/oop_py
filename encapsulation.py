# smartphone.py

class Smartphone:
    """
    A simple Smartphone with basic features.
    Encapsulation: battery is kept "private-ish" 
    """
    def __init__(self, brand, model, storage_gb):
        self.brand = brand
        self.model = model
        self.storage_gb = storage_gb
        self.__battery = 100       
        self.apps = []

    # ----- Encapsulation helpers -----
    def _use_battery(self, amount):
        """Decrease battery safely (child classes can use this)."""
        self.__battery = max(0, self.__battery - amount)

    def get_battery(self):
        """Read-only access to battery level."""
        return self.__battery

    # ----- Behaviours (methods) -----
    def install_app(self, app_name, size_gb):
        """Install an app if there is enough storage."""
        if size_gb <= self.storage_gb:
            self.apps.append(app_name)
            self.storage_gb -= size_gb
            print(f"✅ Installed {app_name}. Storage left: {self.storage_gb} GB")
        else:
            print(f"❌ Not enough storage to install {app_name}.")

    def call(self, contact, minutes):
        """Simulate a call and use a bit of battery."""
        if self.get_battery() == 0:
            print("📵 Battery empty. Please charge first.")
            return
        print(f"📞 Calling {contact} for {minutes} minute(s)...")
        self._use_battery(minutes * 2)  # simple rule: 2% per minute
        print(f"🔋 Battery now: {self.get_battery()}%")

    def charge(self, amount):
        """Add battery, but never above 100%."""
        new_level = min(100, self.get_battery() + amount)
        # Update safely via difference
        self._use_battery(self.get_battery() - new_level)  # negative use subtracts a negative = add
        print(f"⚡ Charged. Battery now: {self.get_battery()}%")

    def info(self):
        print(f"{self.brand} {self.model} | Storage: {self.storage_gb} GB | "
              f"Apps: {len(self.apps)} | Battery: {self.get_battery()}%")

class CameraPhone(Smartphone):
    """
    A Smartphone with a camera feature.
    Inherits everything from Smartphone and adds camera-specific behavior.
    """
    def __init__(self, brand, model, storage_gb, megapixels):
        super().__init__(brand, model, storage_gb)  # call parent constructor
        self.megapixels = megapixels

    def take_photo(self):
        """Take a photo (uses small battery and a tiny bit of storage)."""
        PHOTO_SIZE_GB = 0.1
        if self.get_battery() == 0:
            print("📷❌ Can't take photo. Battery empty.")
            return
        if self.storage_gb < PHOTO_SIZE_GB:
            print("📷❌ Not enough storage to save the photo.")
            return

        self._use_battery(3)          # taking a photo uses 3% battery
        self.storage_gb -= PHOTO_SIZE_GB
        print(f"📷 Click! Saved a {self.megapixels}MP photo."
              f" Storage left: {round(self.storage_gb, 1)} GB | Battery: {self.get_battery()}%")

    # Polymorphism via overriding: we keep the same method name but change behavior slightly
    def install_app(self, app_name, size_gb):
        print("🧩 CameraPhone check: making sure app won't affect camera performance...")
        super().install_app(app_name, size_gb)  # still reuse parent logic


# ---- Demo / quick test ----
if __name__ == "__main__":
    phone = Smartphone("Nokia", "Lite", 8)
    phone.info()
    phone.install_app("Maps", 1)
    phone.call("Mum", 5)
    phone.charge(10)
    phone.info()

    print("\n--- CameraPhone demo ---")
    cam_phone = CameraPhone("Pixel", "7a", 10, 64)
    cam_phone.info()
    cam_phone.take_photo()
    cam_phone.install_app("Photo Editor", 2)
    cam_phone.take_photo()
    cam_phone.call("Bestie", 3)
    cam_phone.info()
