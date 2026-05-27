const fs = require("fs");
const path = require("path");

async function main() {
  const [deployer] = await ethers.getSigners();
  console.log("Deploying with account:", deployer.address);

  const AttackRegistry = await ethers.getContractFactory("AttackRegistry");
  const contract = await AttackRegistry.deploy();
  await contract.waitForDeployment();

  const address = await contract.getAddress();
  console.log("Contract deployed to:", address);

  // Auto-save ABI
  const artifact = require("../artifacts/contracts/AttackRegistry.sol/AttackRegistry.json");
  fs.writeFileSync(
    path.join(__dirname, "../data/contract_abi.json"),
    JSON.stringify(artifact.abi, null, 2)
  );

  // Auto-save address
  fs.writeFileSync(
    path.join(__dirname, "../data/contract_address.txt"),
    address
);

  console.log("ABI saved to data/contract_abi.json");
  console.log("Address saved to data/contract_address.txt");
}

main().catch((error) => {
  console.error(error);
  process.exit(1);
});
